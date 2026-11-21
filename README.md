# Not All Perturbations Decontaminate — CTiML project

Proposal: [`project_proposal.pdf`](project_proposal.pdf). We contaminate StarCoderBase on leaked HumanEval
solutions and test which DyCodeEval rewrites still let the model reproduce the memorized solution.

**Where we are.** Rewriting only the docstring leaves the solution recoverable. Renaming the function and its
parameters as well (entry → `f`, params → `a, b, …`) makes performance drop much further, for both LoRA and
full fine-tuning (1B, sampled pass@1):

| 1B, 100% leakage, epoch 200 | HumanEval orig → renamed | DyCodeEval orig → renamed |
|---|---|---|
| base | 12.9 → 10.7 | 8.3 → 4.6 |
| LoRA | 78.7 → 40.5 | 15.3 → 7.0 |
| full FT | 96.8 → 66.0 | 60.2 → 18.5 |

Embedding similarity does **not** reliably tell good from bad rewrites. **Next idea:** use the model's
**attention**, i.e. which prompt tokens it attends to when producing the memorized solution. A rewrite should
be *good* when it replaces those tokens. We need this for **1B, 3B and 7B × {LoRA, full FT}**.

## Checkpoint status (Newton)

| | LoRA | full FT |
|---|---|---|
| 1B | ✅ 4 leakage levels × 8 epochs | ✅ 4 leakage levels × 9 epochs |
| 3B | ❌ **to train** | ❌ **to train** |
| 7B | ✅ 100pct × 8 epochs (**not evaluated yet**) | ❌ **to train** (FSDP run crashed at epoch ~5) |
| 15.5B | ✅ (extra, not required) | — |

Trained runs live in `/lustre/fs1/home/es256599/FSE_27/important_files/results_new/` (read-only, granted per NID).
Epoch milestones: `0 5 10 (15) 20 30 50 100 150 200`, where 15 exists for full FT only.

## Layout

```
data/                         inputs + existing results (no model weights)
  HumanEval.jsonl, manifests/   HumanEval + the 127-task DyCodeEval manifest (5 rewrites each)
  renamed_codegen/              inputs.jsonl: 1524 prompts = 127 tasks × (orig + 5 rewrites) × {original, renamed}
                                + existing generations, scored*.jsonl, summary*.csv for 1B base/LoRA/full
  renamed_dataset/              the same prompts as browsable .py files + mapping.json
  docstring_swap*/              control: every task gets another task's docstring
  token_probs*/                 prompt+canonical texts (input for token-level / attention analysis)
  eval_results/                 greedy HumanEval/DyCodeEval results of the trained runs, per epoch
  memorized_instances*.txt      tasks whose rewrites still reproduce the canonical solution verbatim
scripts/
  fine_tuning_scripts/          LoRA + full FT trainers
  code_generation_scripts/      build renamed/swap inputs, generate code, BigCode harness task (bigcode_harness/)
  codegen_evaluation_scripts/   execute + score (pass@k, verbatim copies, edit distance), summaries, plots
  attribution_scripts/          token-level attribution (integrated gradients); starting point for attention
  slurm_scripts/                one SLURM job per step (all paths configurable, see top of each file)
  copy_models.sh                copy trained checkpoints into your own runs/
```

## Setup on Newton (once)

```bash
git clone <this repo> ~/CTiML && cd ~/CTiML
module load python cuda
python3.11 -m venv ~/envs/ctiml && source ~/envs/ctiml/bin/activate && pip install -r requirements.txt
hf auth login                 # first accept the license on huggingface.co/bigcode/starcoderbase-{1b,3b,7b}
export HF_HOME=$HOME/hf_cache # jobs run offline: download models + training data on the login node
hf download bigcode/starcoderbase-3b && hf download bigcode/starcoderbase-7b && hf download bigcode/starcoderbase-1b
python -c "from datasets import load_dataset; load_dataset('HeyixInn0/Reorganized-humaneval')"
bash scripts/code_generation_scripts/bigcode_harness/setup_harness.sh   # harness + custom dycodeeval-paper task
bash scripts/copy_models.sh   # existing checkpoints (100pct, ~25 GB) -> ./runs/
```

Always submit from the repo root and add `--exclude=evc11` (that node's GPU is broken). Use `--export=ALL,...`;
a bare `--export=VAR=` wipes the environment. Jobs read `RUNS_ROOT` (default `./runs`), `VENV`
(default `~/envs/ctiml`) and `HF_HOME` (default `~/hf_cache`).

## 1. Fine-tune the missing models

Same recipe as the existing runs (seed 66, max_length 512, 200 epochs, batch 1):
**LoRA** r=8/α=16 on `c_attn`, lr 5e-5, linear schedule. **Full FT** lr 1e-5, constant, padding masked.

```bash
sbatch --exclude=evc11 --export=ALL,SIZE=3b,FRACTION=1.00 scripts/slurm_scripts/finetune_lora.slurm
sbatch --exclude=evc11 --export=ALL,SIZE=3b,FRACTION=1.00 scripts/slurm_scripts/finetune_full.slurm
sbatch --exclude=evc11 --export=ALL,FRACTION=1.00 scripts/slurm_scripts/finetune_full_7b_single_gpu.slurm
```

Output goes to `runs/starcoderbase_<size>_{dycodeeval_exact_overfit,full_finetune}/100pct/milestones/epoch_NNN_{adapter,model}`.
Start with 100pct; the other leakage levels (`FRACTION=0.25/0.50/0.75`) are optional. 7B full FT uses Adafactor
on one H100 (AdamW needs 2 GPUs; that FSDP run hung on NCCL), so mention this in the report.

## 2. Generate code

**Original benchmarks across epochs** (BigCode harness, greedy; writes into the run folder):

```bash
R=$PWD/runs/starcoderbase_3b_full_finetune
sbatch --exclude=evc11 --export=ALL,DECODING=greedy,RUN_ROOT=$R,MODEL_ID=bigcode/starcoderbase-3b,MILESTONE_KIND=model,EPOCHS="0 5 10 15 20 30 50 100 150 200" scripts/slurm_scripts/codegen_humaneval_harness.slurm
sbatch --exclude=evc11 --export=ALL,DECODING=greedy,RUN_ROOT=$R,MODEL_ID=bigcode/starcoderbase-3b,MILESTONE_KIND=model,EPOCHS="0 5 10 15 20 30 50 100 150 200" scripts/slurm_scripts/codegen_dycodeeval_harness.slurm
```

LoRA runs: use `MILESTONE_KIND=adapter` and omit epoch 15.

**Original vs. renamed, HumanEval + DyCodeEval** (one job per model; array 0 = base, 1 = LoRA, 2 = full FT):

```bash
sbatch --exclude=evc11 --array=0-2 --export=ALL,SIZE=3b scripts/slurm_scripts/codegen_renamed.slurm          # greedy, epoch 200
sbatch --exclude=evc11 --array=0-2 --export=ALL,SIZE=3b,N_SAMPLES=5,TEMPERATURE=0.2,GEN_SUBDIR=generations_t0.2_n5 scripts/slurm_scripts/codegen_renamed.slurm
sbatch --exclude=evc11 --array=0-2 --export=ALL,SIZE=3b,EXP=docstring_swap scripts/slurm_scripts/codegen_renamed.slurm   # control
```

Generations are appended to `data/<EXP>/<GEN_SUBDIR>/<alias>.jsonl` with alias `3b_100pct_ep200_{base,lora,full}`
(the 1B ones keep the plain names `base/lora/full`). Jobs are resumable.

## 3. Evaluate (CPU, login node or laptop)

```bash
python scripts/codegen_evaluation_scripts/score_humaneval_subset.py --root runs/starcoderbase_3b_full_finetune --subdir bigcode_humaneval_greedy
bash   scripts/codegen_evaluation_scripts/score_dycodeeval_all_checkpoints.sh runs/starcoderbase_3b_full_finetune
python scripts/codegen_evaluation_scripts/summarize_greedy_contamination.py --root runs/starcoderbase_3b_full_finetune --label "3B full FT"

python scripts/codegen_evaluation_scripts/score_renamed_codegen.py             # -> data/renamed_codegen/scored.jsonl, summary.csv
python scripts/codegen_evaluation_scripts/summarize_renamed_accuracy.py        # orig -> renamed drop
python scripts/codegen_evaluation_scripts/score_renamed_divergence.py --metric edit
```

Add `--gen-dir data/renamed_codegen/generations_t0.2_n5` to the scorer, or `--tag _t0.2_n5` to the summaries,
for sampled runs, and `--data-dir data/docstring_swap` for the swap control.
**Labels:** `scored.jsonl` has one row per (model, prompt). A rewrite is *bad* (leaky) when `verbatim` is true
or `edit_similarity` ≥ 0.95, and *good* otherwise.

## 4. Attention extraction (Hongjie + Osama): push the results to this repo

**Question:** which prompt tokens does the model attend to while it produces the memorized solution, and does a
rewrite or renaming remove them? Eshgin will download your results, analyze them and build the presentation,
so the **output format below matters more than the code**.

**Input:** `data/token_probs_renamed/inputs.jsonl`, with 1524 rows = 127 tasks × {HumanEval original + 5 DyCodeEval
rewrites} × {original names, renamed}. Each row has `id`, `task`, `variant` (`orig`, `p1`–`p5`), `condition`
(`original`/`renamed`), `prompt`, `solution` (canonical body), `text` = prompt + solution, `boundary` (char index
where the solution starts) and `mapping` (renamed identifiers). Optional control: `data/docstring_swap/inputs.jsonl`.

**Models:** for 1B, 3B and 7B: base (epoch 0), LoRA epoch 200 and full FT epoch 200, i.e. 9 models. Name them
`<size>_<kind>`, e.g. `3b_lora`; extra epochs as `3b_lora_ep050`.

**Method:** teacher-force `text` once with `output_attentions=True` (`attn_implementation="eager"`; merge the LoRA
adapter first). For every prompt token, average the attention it receives from all solution tokens over heads.
Write a new `scripts/attribution_scripts/extract_attention.py` and `scripts/slurm_scripts/attention.slurm`.
Copy the model selection from `attribution.slurm` and `load_model` from `score_token_probs.py`.

**Output: commit to `results/attention/`, one set per model:**

| file | content |
|---|---|
| `<alias>.jsonl.gz` | one line per input row: `id, task, benchmark` (`HumanEval`/`DyCodeEval`)`, variant, condition, model, tokens, offsets` (char spans in `prompt`)`, region, attn, attn_by_depth` |
| `<alias>_regions.csv` | one row per input row: `id, task, benchmark, variant, condition` + share of attention per region + top-10 tokens |
| `<alias>_meta.json` | model path, epoch, layers/heads, date, git commit of the script |

- `attn`: per prompt token, mean over layers and heads, normalized to sum to 1 over the prompt.
  `attn_by_depth`: the same for 4 layer quartiles (early → late). Round to 5 decimals.
- `region` per token: `name` (entry-point name), `params` (parameter names in the `def` line), `types`,
  `docstring` (prose), `examples` (lines with `>>>`, `Example`, `=>`, `➞`, `Input:`), `imports`, `other`.
- Keep each file under 50 MB. Full per-head tensors stay on Newton.
- Labels join on `id`: `data/renamed_codegen/scored.jsonl` (`model` = `base/lora/full` for 1B,
  `<size>_100pct_ep200_<kind>` otherwise) has `verbatim`, `edit_similarity` and `passed` for the same 1524 prompts.

**Pushing:** one branch per person, then a pull request. Commit scripts + `results/attention/`, never `runs/` or
weights. Push each model as soon as it is done, not all at the end.

Keep these rules: restrict HumanEval to the **127 tasks** that have 5 rewrites; DyCodeEval row `i` is task
`i//5`, rewrite `i%5`; compare **function bodies only**; average per task, not per generation.

## Who does what (proposal)

| | fine-tune + generate + evaluate | attention (section 4) |
|---|---|---|
| **Hongjie** | 3B LoRA + 3B full FT | writes `extract_attention.py`; runs 1B (existing models) and 3B |
| **Osama** | 7B full FT; evaluate 7B LoRA + 7B full FT | runs 7B with Hongjie's script |
| **Eshgin** | answers questions, reviews PRs | analysis of the pushed results, presentation |

Each model needs: fine-tune (100pct) → harness HumanEval/DyCodeEval across epochs → `codegen_renamed`
(greedy, sampled, docstring swap) → scoring → attention at epoch 200 (base = epoch 0) → push.
**Start the fine-tuning first**: 3B/7B training takes many hours, and the 1B attention work can run meanwhile.
