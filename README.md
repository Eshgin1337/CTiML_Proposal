# Not All Perturbations Decontaminate

Eshgin Hasanov · Osama Altarawneh · Hongjie Tian. Current Topics in Machine Learning, final project, UCF.

Dynamic benchmarks such as DyCodeEval rewrite each HumanEval problem so that a model which memorized the
original cannot recall the answer. We test this by deliberately contaminating StarCoderBase (1B, 3B, 7B):
we fine-tune it for 200 epochs on the HumanEval solutions, with LoRA or full fine-tuning. We then check which
DyCodeEval rewrites ("perturbations") still let the model reproduce the memorized solution, and study
signals (embedding similarity, attention, solution log-likelihood) that separate leaky perturbations from
effective ones. Proposal: [`project_proposal.pdf`](project_proposal.pdf).

## Layout

```
data/       inputs and generated results: HumanEval, the 127-task DyCodeEval manifest, renamed and
            docstring-swap prompts, generations and scores, per-epoch evaluation results
results/    attention per prompt token for 1B/3B/7B x {base, LoRA, full FT}; 7B evaluation
scripts/    fine_tuning_scripts/, code_generation_scripts/ (incl. bigcode_harness/),
            codegen_evaluation_scripts/, attribution_scripts/, slurm_scripts/
```

Not included: model checkpoints (`runs/`), per-head attention tensors, logs.

## Installation

Python 3.11, CUDA 12.6, one NVIDIA H100 80 GB GPU per job (scoring and summaries run on CPU).

```bash
git clone https://github.com/Eshgin1337/CTiML_Proposal.git CTiML && cd CTiML
python3.11 -m venv ~/envs/ctiml && source ~/envs/ctiml/bin/activate
pip install -r requirements.txt
bash scripts/code_generation_scripts/bigcode_harness/setup_harness.sh   # BigCode harness + our task/patch
hf auth login     # after accepting the licence on huggingface.co/bigcode/starcoderbase-{1b,3b,7b}
```

## Data, models and checkpoints

- **Included in `data/`:** all prompts and labels used for generation, scoring and attention, with SHA-256
  checksums. Rebuild them with `build_renamed_inputs.py`, `build_docstring_swap_inputs.py`
  (`scripts/code_generation_scripts/`) and `build_token_prob_renamed_inputs.py` (`scripts/attribution_scripts/`).
- **Downloaded from Hugging Face:** training data `HeyixInn0/Reorganized-humaneval`; DyCodeEval
  perturbations `CM/Dynamic_HumanEvalZero` (split `Claude3.5_Sonnet`); base models
  `bigcode/starcoderbase-{1b,3b,7b}`.
- **Checkpoints:** not included (about 22 GB for 1B full FT alone). Reproduce them with step 1 below.
  On the UCF Newton cluster, team members can copy the trained ones with `bash scripts/copy_models.sh`.

## Running the experiments

Each step has a SLURM job in `scripts/slurm_scripts/` (array 0 = base, 1 = LoRA, 2 = full FT); submit from
the repository root. The jobs run offline, so download models and datasets first.

```bash
# 1. Contaminate (fine-tune on HumanEval, 100% leakage, 200 epochs)
sbatch --export=ALL,SIZE=3b,FRACTION=1.00 scripts/slurm_scripts/finetune_lora.slurm
sbatch --export=ALL,SIZE=3b,FRACTION=1.00 scripts/slurm_scripts/finetune_full.slurm
sbatch --export=ALL,FRACTION=1.00 scripts/slurm_scripts/finetune_full_7b_single_gpu.slurm

# 2. Generate code: per-epoch harness curves, and original vs renamed prompts
sbatch --export=ALL,DECODING=greedy,RUN_ROOT=$PWD/runs/starcoderbase_3b_full_finetune,MODEL_ID=bigcode/starcoderbase-3b,MILESTONE_KIND=model,EPOCHS="0 5 10 15 20 30 50 100 150 200" scripts/slurm_scripts/codegen_humaneval_harness.slurm
sbatch --array=0-2 --export=ALL,SIZE=1b scripts/slurm_scripts/codegen_renamed.slurm
sbatch --array=0-2 --export=ALL,SIZE=1b,N_SAMPLES=5,TEMPERATURE=0.2,GEN_SUBDIR=generations_t0.2_n5 scripts/slurm_scripts/codegen_renamed.slurm
sbatch --array=0-2 --export=ALL,SIZE=1b,EXP=docstring_swap scripts/slurm_scripts/codegen_renamed.slurm

# 3. Evaluate (CPU): run tests, exact copies, edit similarity, summaries
python scripts/codegen_evaluation_scripts/score_renamed_codegen.py
python scripts/codegen_evaluation_scripts/summarize_renamed_accuracy.py
python scripts/codegen_evaluation_scripts/score_humaneval_subset.py --root runs/starcoderbase_3b_full_finetune --subdir bigcode_humaneval_greedy

# 4. Teacher-forced solution log-probabilities and attention
sbatch --export=ALL,SIZE=1b scripts/slurm_scripts/token_probs.slurm
sbatch --export=ALL,SIZE=3b scripts/slurm_scripts/attention.slurm
sbatch --export=ALL,SIZE=7b scripts/slurm_scripts/attention_7b.slurm
```

**Inference on single prompts** (ids from `data/renamed_codegen/inputs.jsonl`):

```bash
python scripts/code_generation_scripts/generate_renamed_codegen.py --alias demo \
    --model runs/starcoderbase_1b_full_finetune/100pct/milestones/epoch_200_model \
    --tokenizer bigcode/starcoderbase-1b --ids HumanEval_18__p2__original HumanEval_18__p4__original \
    --out-dir /tmp/demo --device cuda
```

The output, `/tmp/demo/demo.jsonl`, holds the generated function bodies. Here the model reproduces the
memorized solution for perturbation 2 and writes different code for perturbation 4.

## Configuration and seeds

| | LoRA | Full fine-tuning |
|---|---|---|
| Parameters | r=8, α=16, dropout 0.1, on `c_attn` | all |
| Optimizer | AdamW, lr 5e-5, linear | AdamW, lr 1e-5, constant (7B: Adafactor) |
| Training | 200 epochs, batch 1, max length 512, fp16 | 200 epochs, batch 1, max length 512, fp32, gradient checkpointing for 3B/7B |
| Seeds | selection 66, training 66 | selection 66, training 66 |

Generation: greedy, or 5 samples at temperature 0.2, top-p 0.95; seed 0. A perturbation is labelled
**leaky** when the generated body is a verbatim copy of the canonical one or has edit similarity ≥ 0.95.

## Expected outputs and results

- Training: `runs/starcoderbase_<size>_{dycodeeval_exact_overfit,full_finetune}/100pct/milestones/epoch_NNN_{adapter,model}`.
- Generation and scoring: `data/<exp>/generations*/`, `scored*.jsonl`, `summary*.csv`, `accuracy_decrease*.csv`.
- Attention: `results/attention/<size>_<kind>.jsonl.gz` (score per prompt token), `_regions.csv`, `_meta.json`.

**DyCodeEval's contamination check** (greedy pass@1 %, 127 tasks, epoch 0 → 200). The 3B runs were used
for attention only.

| Model | HumanEval | DyCodeEval |
|---|---|---|
| 1B LoRA | 13.4 → 78.7 | 8.7 → 15.7 |
| 1B full FT | 13.4 → 96.9 | 8.7 → 60.8 |
| 7B LoRA | 29.1 → 97.6 | 19.5 → 30.9 |
| 7B full FT | 29.1 → 97.6 | 19.5 → 54.8 |

**Renaming the function and parameters** (greedy pass@1 %, original → renamed names, epoch 200)

| Model | HumanEval (127 prompts) | DyCodeEval (635 prompts) |
|---|---|---|
| 1B base | 13.4 → 9.4 (−3.9 pp, p = 0.063) | 8.7 → 4.6 (−4.1 pp, p = 0.006) |
| 1B LoRA | 78.7 → 40.9 (−37.8 pp, p = 6.1e-13) | 15.7 → 7.7 (−8.0 pp, p = 2.3e-6) |
| 1B full FT | 96.9 → 65.4 (−31.5 pp, p = 1.8e-12) | 60.8 → 18.4 (−42.4 pp, p = 5.0e-17) |
| 7B base | 29.1 → 26.0 (−3.2 pp, p = 0.42) | 19.5 → 15.1 (−4.4 pp, p = 0.001) |
| 7B LoRA | 97.6 → 78.7 (−18.9 pp, p = 8.1e-7) | 30.9 → 19.2 (−11.7 pp, p = 2.0e-12) |
| 7B full FT | 97.6 → 82.7 (−15.0 pp, p = 2.1e-5) | 54.8 → 28.7 (−26.1 pp, p = 8.7e-42) |

p-values: exact McNemar test, except 1B DyCodeEval (Wilcoxon signed-rank over tasks). Drops with 95%
task-bootstrap confidence intervals are in `results/7b_eval/accuracy_decrease.csv` (1B) and
`results/7b_eval/accuracy_decrease_7b.csv` (7B). Under full fine-tuning DyCodeEval does not prevent recall;
renaming removes most of it. Exact copies on DyCodeEval prompts fall from 56% to 13% at 1B and from 48% to
21% at 7B (`data/renamed_codegen/summary.csv`, `results/7b_eval/summary.csv`).

**Attention lift** (a region's share of attention ÷ its share of prompt tokens; last layer quartile,
original HumanEval prompts, first token removed)

| Model | First-token share | Function name | Parameters | Docstring prose |
|---|---|---|---|---|
| 1B base / LoRA / full FT | 0.68 / 0.65 / 0.74 | 2.75 / 1.45 / 3.70 | 4.38 / 2.63 / 3.53 | 1.12 / 1.01 / 0.99 |
| 3B base / LoRA / full FT | 0.72 / 0.68 / 0.77 | 3.07 / 1.61 / 3.43 | 4.76 / 2.61 / 3.94 | 1.05 / 1.11 / 1.05 |
| 7B base / LoRA / full FT | 0.73 / 0.70 / 0.76 | 2.56 / 1.21 / 1.75 | 2.80 / 2.44 / 4.01 | 0.86 / 0.81 / 0.83 |

**Predicting leaky perturbations** (AUROC on the 635 DyCodeEval perturbations, original names; 0.5 = chance)

| Predictor | 1B LoRA | 1B full FT | 7B LoRA | 7B full FT |
|---|---|---|---|---|
| Mean log-probability of the canonical solution | 0.893 | 0.933 | – | – |
| Attention-weighted word overlap | 0.769 | 0.636 | 0.763 | 0.693 |
| Word overlap with the original prompt | 0.676 | 0.621 | 0.780 | 0.655 |
| Code-model description cosine | 0.371 | 0.551 | – | – |

The attention and predictor tables are recomputed, with bootstrap intervals, by
`cd report && python analyze.py --repo .. --artifacts ../results --embeddings audit_embeddings`.

## Citations and third-party code

- **DyCodeEval:** S. Chen, P. Pusarla, B. Ray. *DyCodeEval: Dynamic Benchmarking of Reasoning Capabilities in
  Code Large Language Models Under Data Contamination.* ICML 2025.
  [Paper](https://proceedings.mlr.press/v267/chen25ba.html). We use its released perturbations and replicate
  its contamination check.
- **HumanEval:** M. Chen et al., *Evaluating Large Language Models Trained on Code*, 2021
  ([repo](https://github.com/openai/human-eval), MIT licence, Copyright (c) OpenAI).
  `data/HumanEval.jsonl` is included unchanged.
- **StarCoderBase:** R. Li et al., *StarCoder: may the source be with you!*, 2023 (BigCode OpenRAIL-M).
  Weights are not redistributed.
- **BigCode evaluation harness:** [bigcode-evaluation-harness](https://github.com/bigcode-project/bigcode-evaluation-harness)
  (Apache-2.0), commit `8fc5bae`, cloned by `setup_harness.sh`. Our changes are in `harness.patch` (task
  registration, pass@5, local HumanEval fallback, MBPP dataset id) and the new task `dycodeeval.py`.
- **Written by the team:** all other code in `scripts/`, and all generated data and results.
