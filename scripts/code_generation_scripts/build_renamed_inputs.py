"""Build the identifier-renaming codegen dataset (original vs renamed), with validation.

For the 127 eligible tasks x {orig HumanEval, p1..p5 DyCodeEval} = 762 prompts, emit two
conditions: `original` (unchanged, regenerated in the same pipeline as a control) and
`renamed`:
  * the entry function is renamed to `f` (signature, docstring examples/doctests,
    recursive calls in the canonical solution)
  * its parameters are renamed to a, b, c, ... in signature order, skipping any letter
    already used as an identifier in that task's prompt or canonical solution
  * helper functions are left untouched (names, parameters, bodies)

Docstring rules (only the entry function's docstring is edited):
  * entry name: renamed wherever it appears as a whole word if it is identifier-like
    (contains `_`, a digit, or inner capitals, or is not an English word); if it is an
    English word (e.g. `derivative`, `longest`), only where it is used as a name:
    followed by `(` or preceded by "function "
  * parameters: renamed wherever they appear as a whole word if identifier-like
    (single letters, `lst`, `arr`, `planet1`, ...); English-word parameters (`numbers`,
    `string`, `text`, ...) are left in prose, where they read as ordinary words
Every substitution and every remaining old-name mention is written to the audit file.

Validation (the script exits non-zero if any fails):
  1. renamed prompt + renamed canonical parses, and its Python token stream equals the
     original's with exactly the mapped NAME tokens changed (docstring excepted)
  2. helper functions are byte-identical
  3. the renamed canonical solution passes the renamed tests, and the original passes
     the original tests, for all 762 prompts (executed)
  4. no old entry name survives outside documented English-prose mentions

    python scripts/code_generation_scripts/build_renamed_inputs.py
writes data/renamed_codegen/{inputs.jsonl, inputs.sha256, audit.md, validation.json}
"""
import ast
import hashlib
import io
import json
import os
import re
import sys
import tokenize
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from evaluate_dycodeeval_pass5 import make_test, run_check  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/renamed_codegen"
TOKEN_INPUTS = ROOT / "data/token_probs/inputs.jsonl"
MANIFEST = ROOT / "data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"

# Names that are ordinary English words. Entry names in this set are renamed in prose only
# when used as a name; parameters in this set are left in prose.
ENGLISH = set("""
add base brackets capacity common compare date decimal derivative digits encode encrypt
exchange extensions game grades grid guess intersection longest maximum message monotonic
multiply number numbers operand operations operator pluck prefix search sentence shift
simplify solution solve string strings substring text threshold value word words fib tri
""".split())


# English-word parameters that the original HumanEval docstring uses as variable names.
# Reviewed by hand against audit.md; each entry is (parameter, regex the text just before
# the mention must match). Only the original HumanEval prompts need these; the DyCodeEval
# rewrites use these words only as English.
FORCE_RENAME = {
    "HumanEval_44": [("base", r"to $")],
    "HumanEval_56": [("brackets", r'"""\s*$')],
    "HumanEval_61": [("brackets", r'"""\s*$')],
    "HumanEval_65": [("shift", r"right by $"), ("shift", r"If $")],
    "HumanEval_129": [("grid", r"Input: $")],
    "HumanEval_140": [("text", r"a string $")],
    "HumanEval_143": [("sentence", r"Input: $"), ("sentence", r"len\($"), ("sentence", r"\* $")],
    "HumanEval_160": [("operator", r"(lists |length of |Example:\s*)$"), ("operand", r"(and |of )$")],
}


FORCE_CAPITALISED = {"HumanEval_160": [("operator", "Operator"), ("operand", "Operand")]}


def forced(task, variant, name, before):
    return variant == "orig" and any(n == name and re.search(rx, before) for n, rx in FORCE_RENAME.get(task, []))


def identifier_like(name):
    return "_" in name or any(ch.isdigit() for ch in name) or bool(re.search(r"[a-z][A-Z]", name)) \
        or len(name) == 1 or name not in ENGLISH


def word_re(name):
    # whole word, not part of a contraction or a quoted literal like 'c' / "s"
    return rf"(?<![\w'’\"]){re.escape(name)}(?![\w'’\"])"


def entry_function(tree, entry):
    return next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)


def line_offsets(text):
    offs, pos = [0], 0
    for line in text.splitlines(keepends=True):
        pos += len(line)
        offs.append(pos)
    return offs


def abs_pos(offs, lineno, col):
    return offs[lineno - 1] + col


def identifiers(tree):
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name):
            out.add(n.id)
        elif isinstance(n, ast.arg):
            out.add(n.arg)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            out.add(n.name)
        elif isinstance(n, ast.alias):
            out.add((n.asname or n.name).split(".")[0])
    return out


def build_mapping(prompt, body, entry):
    tree = ast.parse(prompt + body)
    fn = entry_function(tree, entry)
    params = [a.arg for a in fn.args.args]
    taken = identifiers(tree) - set(params) - {entry}
    letters = [c for c in "abcdeghijklmnopqrstuvwxyz" if c not in taken]   # 'f' is the function
    mapping = {p: letters[i] for i, p in enumerate(params)}
    return mapping, sorted(taken & set("abcdefghijklmnopqrstuvwxyz"))


class NameCollector(ast.NodeVisitor):
    """Positions of Name nodes inside the entry function that refer to its parameters
    (respecting shadowing by nested functions, lambdas and comprehensions) or to the entry
    function itself (recursion)."""

    def __init__(self, params, entry):
        self.params, self.entry, self.hits, self.shadow = set(params), entry, [], [set()]

    def _scoped(self, node, bound):
        self.shadow.append(self.shadow[-1] | (bound & self.params))
        self.generic_visit(node)
        self.shadow.pop()

    def visit_FunctionDef(self, node):
        args = node.args
        bound = {a.arg for a in args.args + args.kwonlyargs + args.posonlyargs}
        bound |= {a.arg for a in (args.vararg, args.kwarg) if a}
        bound |= {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
        self._scoped(node, bound)

    visit_Lambda = visit_FunctionDef

    def _comp(self, node):
        bound = {n.id for g in node.generators for n in ast.walk(g.target) if isinstance(n, ast.Name)}
        self._scoped(node, bound)

    visit_ListComp = visit_SetComp = visit_GeneratorExp = visit_DictComp = _comp

    def visit_Name(self, node):
        if (node.id in self.params and node.id not in self.shadow[-1]) or node.id == self.entry:
            self.hits.append(node)


def patch(text, edits):
    """edits: [(start, end, replacement)] on absolute offsets, non-overlapping."""
    for start, end, rep in sorted(edits, reverse=True):
        text = text[:start] + rep + text[end:]
    return text


def rename_program(prompt, body, entry, mapping, audit, task=None, variant=None):
    """Rename prompt (signature + docstring) and canonical body; return (prompt', body')."""
    full = prompt + body
    tree = ast.parse(full)
    offs = line_offsets(full)
    fn = entry_function(tree, entry)
    rename = dict(mapping, **{entry: "f"})
    edits = []
    # 1. the def name
    def_line = full[offs[fn.lineno - 1]:offs[fn.lineno]]
    m = re.search(rf"\bdef\s+({re.escape(entry)})\b", def_line)
    edits.append((offs[fn.lineno - 1] + m.start(1), offs[fn.lineno - 1] + m.end(1), "f"))
    # 2. parameters in the signature
    for a in fn.args.args:
        s = abs_pos(offs, a.lineno, a.col_offset)
        edits.append((s, s + len(a.arg), mapping[a.arg]))
    # 3. the docstring
    doc_node = fn.body[0] if fn.body and isinstance(fn.body[0], ast.Expr) and \
        isinstance(getattr(fn.body[0], "value", None), ast.Constant) and isinstance(fn.body[0].value.value, str) else None
    if doc_node is not None:
        ds = abs_pos(offs, doc_node.lineno, doc_node.col_offset)
        de = abs_pos(offs, doc_node.end_lineno, doc_node.end_col_offset)
        doc = full[ds:de]
        doc_edits = []
        for old, new in rename.items():
            if old == new:
                continue
            for mm in re.finditer(word_re(old), doc):
                before, after = doc[max(0, mm.start() - 20):mm.start()], doc[mm.end():mm.end() + 1]
                if old == entry:
                    ok = identifier_like(old) or after == "(" or before.endswith("function ")
                else:
                    ok = identifier_like(old) or forced(task, variant, old, before)
                ctx = doc[max(0, mm.start() - 35):mm.end() + 25].replace("\n", "⏎")
                audit.append(("renamed" if ok else "kept", old, new if ok else old, ctx))
                if ok:
                    doc_edits.append((ds + mm.start(), ds + mm.end(), new))
        # capitalised sentence-initial uses ("Operand is a list ...") of forced parameters
        for param, surface in FORCE_CAPITALISED.get(task, []) if variant == "orig" else []:
            for mm in re.finditer(word_re(surface), doc):
                ctx = doc[max(0, mm.start() - 35):mm.end() + 25].replace("\n", "⏎")
                audit.append(("renamed", surface, mapping[param], ctx))
                doc_edits.append((ds + mm.start(), ds + mm.end(), mapping[param]))
        edits += doc_edits
    # 4. canonical body: parameter references and recursive calls (scope-aware)
    collector = NameCollector(mapping, entry)
    for stmt in fn.body[1 if doc_node is not None else 0:]:
        collector.visit(stmt)
    for node in collector.hits:
        s = abs_pos(offs, node.lineno, node.col_offset)
        edits.append((s, s + len(node.id), rename[node.id]))
    new_full = patch(full, edits)
    boundary = len(prompt) + sum(len(r) - (e - s) for s, e, r in edits if s < len(prompt))
    return new_full[:boundary], new_full[boundary:]


def py_tokens(text):
    toks = []
    for t in tokenize.generate_tokens(io.StringIO(text).readline):
        if t.type in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT,
                      tokenize.COMMENT, tokenize.ENDMARKER):
            continue
        toks.append((t.type, t.string))
    return toks


def check_token_equivalence(orig_full, new_full, rename, entry):
    a, b = py_tokens(orig_full), py_tokens(new_full)
    if len(a) != len(b):
        return f"token count {len(a)} != {len(b)}"
    in_entry_doc = False
    for (ta, sa), (tb, sb) in zip(a, b):
        if ta != tb:
            return f"token type differs: {sa!r} vs {sb!r}"
        if sa == sb:
            continue
        if ta == tokenize.NAME and rename.get(sa) == sb:
            continue
        if ta == tokenize.STRING:   # the entry docstring (checked by the audit instead)
            in_entry_doc = True
            continue
        return f"unexpected change: {sa!r} -> {sb!r}"
    return None


def helper_sources(text, entry):
    tree = ast.parse(text)
    return [ast.get_source_segment(text, n) for n in tree.body if isinstance(n, ast.FunctionDef) and n.name not in (entry, "f")]


def main():
    os.environ.setdefault("HF_DATASETS_OFFLINE", "1")
    from datasets import load_dataset
    manifest = json.loads(MANIFEST.read_text())
    dynamic = load_dataset(manifest["dataset_hf_name"], split=manifest["split"])
    humaneval = {h["task_id"].replace("/", "_"): h for h in map(json.loads, open(ROOT / "data/HumanEval.jsonl"))}
    rows = [json.loads(line) for line in open(TOKEN_INPUTS)]

    mappings, collisions = {}, {}
    for r in rows:
        if r["variant"] == "orig":
            mappings[r["task"]], taken = build_mapping(r["prompt"], r["solution"], r["entry_point"])
            if any(v != chr(97 + i) for i, v in enumerate(mappings[r["task"]].values())):
                collisions[r["task"]] = {"mapping": mappings[r["task"]], "letters_already_used": taken}

    out_rows, audit_lines, failures, checks = [], [], [], []
    for r in rows:
        task, entry, mapping = r["task"], r["entry_point"], mappings[r["task"]]
        rename = dict(mapping, **{entry: "f"})
        fn = entry_function(ast.parse(r["prompt"] + r["solution"]), entry)
        if [a.arg for a in fn.args.args] != list(mapping):
            failures.append(f"{r['id']}: signature differs from the HumanEval original")
            continue
        audit = []
        new_prompt, new_body = rename_program(r["prompt"], r["solution"], entry, mapping, audit, task, r["variant"])
        orig_full, new_full = r["prompt"] + r["solution"], new_prompt + new_body
        problem = check_token_equivalence(orig_full, new_full, rename, entry)
        if problem:
            failures.append(f"{r['id']}: {problem}")
        if helper_sources(orig_full, entry) != helper_sources(new_full, entry):
            failures.append(f"{r['id']}: helper functions changed")
        leftover = [m.start() for m in re.finditer(word_re(entry), new_prompt)] if entry != "f" else []
        kept_entry = sum(1 for a in audit if a[0] == "kept" and a[1] == entry)
        if len(leftover) != kept_entry:
            failures.append(f"{r['id']}: {len(leftover)} entry-name mentions left, {kept_entry} documented")
        audit_lines += [f"| {r['id']} | {kind} | `{old}` → `{new}` | {ctx} |" for kind, old, new, ctx in audit]

        is_orig = r["variant"] == "orig"
        test = humaneval[task]["test"] if is_orig else None
        for condition, prompt, body, name in (("original", r["prompt"], r["solution"], entry),
                                              ("renamed", new_prompt, new_body, "f")):
            # Exactly what the harness fed the model (verified by reproducing its outputs):
            #   HumanEval      : prompt.strip()
            #   dycodeeval-paper: the dataset `prefix` only; the import header
            #                    ("\n".join(import_str) + "\n\n\n") is prepended to the saved
            #                    generation afterwards, so it is kept as exec_prefix for execution.
            exec_prefix = ""
            if is_orig:
                gen_prompt = prompt.strip()
            else:
                exec_prefix = "\n".join(dynamic[r["dataset_row_index"]]["import_str"]) + "\n\n\n"
                if not (prompt.startswith(exec_prefix) and prompt.endswith("\n")):
                    failures.append(f"{r['id']}: unexpected DyCodeEval prompt layout")
                gen_prompt = prompt[len(exec_prefix):-1]
            if is_orig:
                alias = f"{entry} = {name}\n" if name != entry and re.search(rf"\b{entry}\b", test) else ""
                test_code = f"\n\n{alias}{test}\n\ncheck({name})\n"
            else:
                d = dict(dynamic[r["dataset_row_index"]])
                d["entry_func"] = name
                test_code = "\n\n" + make_test(d)
            row = {"id": f"{r['id']}__{condition}", "task": task, "variant": r["variant"], "condition": condition,
                   "entry_point": name, "original_entry_point": entry, "mapping": mapping if condition == "renamed" else {},
                   "gen_prompt": gen_prompt, "exec_prefix": exec_prefix, "canonical_body": body, "test_code": test_code,
                   "dataset_row_index": r["dataset_row_index"]}
            out_rows.append(row)
            checks.append(row)

    # 3. execute every canonical solution against its own tests
    def run(row):
        program = row["exec_prefix"] + row["gen_prompt"] + "\n" + row["canonical_body"].lstrip("\n")
        ok, *_rest = run_check(program, row["test_code"], 20)
        return row["id"], ok
    with ThreadPoolExecutor(8) as pool:
        results = dict(pool.map(run, checks))
    failed_exec = sorted(k for k, ok in results.items() if not ok)
    failures += [f"{k}: canonical solution fails its tests" for k in failed_exec]

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "inputs.jsonl", "w") as f:
        for row in out_rows:
            f.write(json.dumps(row) + "\n")
    digest = hashlib.sha256((OUT / "inputs.jsonl").read_bytes()).hexdigest()
    (OUT / "inputs.sha256").write_text(digest + "  inputs.jsonl\n")
    kept = [l for l in audit_lines if "| kept |" in l]
    (OUT / "audit.md").write_text(
        "# Renaming audit\n\nEvery docstring mention of the entry name or a parameter. `renamed` = substituted; "
        "`kept` = left as an English word (rule in scripts/code_generation_scripts/build_renamed_inputs.py).\n\n"
        f"## Letter collisions\n\n```\n{json.dumps(collisions, indent=1)}\n```\n\n"
        f"## Kept mentions ({len(kept)})\n\n| row | action | name | context |\n|---|---|---|---|\n" + "\n".join(kept) +
        f"\n\n## All mentions ({len(audit_lines)})\n\n| row | action | name | context |\n|---|---|---|---|\n" + "\n".join(audit_lines) + "\n")
    validation = {"rows": len(out_rows), "prompts_per_condition": len(rows), "canonical_executions": len(results),
                  "canonical_passed": sum(results.values()), "failures": failures, "collisions": collisions,
                  "docstring_mentions_renamed": sum("| renamed |" in l for l in audit_lines),
                  "docstring_mentions_kept": len(kept), "sha256": digest}
    (OUT / "validation.json").write_text(json.dumps(validation, indent=2))
    print(json.dumps({k: v for k, v in validation.items() if k != "failures"}, indent=1))
    if failures:
        print(f"\nVALIDATION FAILED ({len(failures)}):\n" + "\n".join(failures[:40]))
        sys.exit(1)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
