"""Package a committed revision with the inputs and scores used in the final report."""
import argparse
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import subprocess
import tarfile
from tempfile import TemporaryDirectory
import zipfile


FILES = [
    "README.md", "requirements*.txt", "project_proposal.pdf", "licenses/*",
    "scripts/*", "report/*", "logs/.gitkeep", "data/HumanEval.jsonl", "data/manifests/*",
    "data/token_probs/inputs*", "data/token_probs/labels.jsonl",
    "data/token_probs_renamed/inputs*", "data/token_probs_renamed/labels.jsonl",
    "results/attention/*.jsonl.gz", "results/7b_eval/*.csv", "results/7b_eval/scored_7b.jsonl",
    "data/eval_results/starcoderbase_1b_*/humaneval_per_problem_cache_bigcode_humaneval_greedy.json",
    "data/eval_results/starcoderbase_1b_*/0*pct/experiment_metadata.json",
    "data/eval_results/starcoderbase_1b_*/0*pct/evaluations/epoch_*/bigcode_dycodeeval_greedy/per_problem_scores.jsonl",
    "data/eval_results/starcoderbase_1b_*/[01]*pct/evaluations/epoch_*/bigcode_dycodeeval_greedy/metrics.json",
]
for dataset in ("renamed_codegen", "docstring_swap"):
    for pattern in ("inputs*", "validation.json", "pairs.csv", "generations/*.jsonl",
                    "scored*.jsonl", "summary*.csv", "accuracy_decrease*.csv"):
        FILES.append(f"data/{dataset}/{pattern}")


def write_archive(output, revision):
    root = Path(__file__).resolve().parents[1]
    archive = ["git", "-C", str(root), "archive", "--format=tar", revision]
    with subprocess.Popen(archive, stdout=subprocess.PIPE) as process:
        with tarfile.open(fileobj=process.stdout, mode="r|") as source, zipfile.ZipFile(
            output, "x", compression=zipfile.ZIP_DEFLATED
        ) as target:
            for member in source:
                if not member.isfile() or not any(fnmatchcase(member.name, p) for p in FILES):
                    continue
                data = source.extractfile(member).read()
                name = Path(member.name).name
                if name == "experiment_metadata.json":
                    metadata = json.loads(data)
                    data = json.dumps({"selected_task_ids": metadata["selected_task_ids"]}).encode()
                elif name == "metrics.json":
                    metrics = json.loads(data)
                    metrics.pop("config", None)  # Node-local paths from the harness invocation.
                    data = json.dumps(metrics).encode()
                info = zipfile.ZipInfo("CTiML/" + member.name)
                info.external_attr = (0o100000 | member.mode) << 16
                target.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
        if process.wait():
            raise SystemExit("git archive failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path for a new ZIP file")
    parser.add_argument("--revision", default="HEAD")
    args = parser.parse_args()
    with TemporaryDirectory(dir=args.output.parent) as temp:
        complete = Path(temp) / "submission.zip"
        write_archive(complete, args.revision)
        os.link(complete, args.output)
