# NLI Neuron Explanation — Onboarding Task (Starting Code)

This repository contains the starting code for the NLI compositional neuron explanation onboarding task, based on the **Compositional Explanations of Neurons** paper (NeurIPS 2020).

Original repository: https://github.com/jayelm/compexp

Only the `nli/` subdirectory is relevant to this task. The `vision/` folder from the upstream repo has been removed.

---

## What this repo is

This is the environment used to generate compositional logical-formula explanations for neurons in a pretrained LSTM (Bowman et al.) model trained on the Stanford Natural Language Inference (SNLI) task. The script `nli/code/analyze.py` runs beam search over linguistic features to find the best formula explaining when each neuron fires.

---

## Workstation & Windows-specific setup

- **OS:** Windows 11 Home
- **CPU:** Intel Core i7 13th Gen (12 logical CPUs)
- **RAM:** 16 GB
- **GPU:** None

The following additional steps were required beyond the upstream README instructions:

1. `spacy==2.2.4` has no wheel for Python 3.12 — installed latest spaCy (`pip install spacy`).
2. `ModuleNotFoundError: No module named 'click'` after spaCy install — fixed with `pip install click`.
3. `ModuleNotFoundError: No module named 'onmt'` — fixed with `pip install OpenNMT-py==1.2.0`.
4. `AttributeError: module 'pyparsing' has no attribute 'operatorPrecedence'` — fixed with `pip install pyparsing==2.4.6`.
5. `KeyError: 'acts'` in multiprocessing workers — Windows uses `spawn` (not `fork`), so child processes don't inherit the `GLOBALS` dict. Fixed by setting `PARALLEL = 0` in `settings.py` to use the built-in `FakePool` sequential mode.
6. `CUDA = True` by default but no GPU present — set `CUDA = False` in `settings.py`.

Key changes from defaults in `nli/code/settings.py`:
```python
CUDA = False
PARALLEL = 0
NEURONS = [473, 280, 1021, 744, 620, 284, 977, 577, 502, 99]
BEAM_SIZE = 5
MAX_FORMULA_LENGTH = 3
```

---

## Results

Full results saved in [`nli/results.txt`](nli/results.txt). Summary:

| Unit | Formula | IoU |
|------|---------|-----|
| 473 | `((NOT hyp:tok:sleeping) AND (hyp:tag:nns OR pre:tag:nn))` | 0.583 |
| 280 | `(((NOT hyp:tok:for) AND pre:tag:nn) AND (NOT hyp:tag:vb))` | 0.415 |
| 744 | `(((NOT oth:overlap:overlap25) AND pre:tag:nn) OR hyp:tok:sleeping)` | 0.327 |
| 1021 | `(((NOT hyp:tok:sitting) AND hyp:tag:nn) AND (NOT hyp:tag:ex))` | 0.326 |
| 620 | `(((NOT oth:overlap:overlap50) AND hyp:tag:nn) AND (NOT hyp:tok:to))` | 0.226 |
| 284 | `(((NOT hyp:tag:jj) AND oth:overlap:overlap25) AND (NOT hyp:tok:to))` | 0.172 |
| 977 | `(((NOT oth:overlap:overlap50) AND hyp:tag:in) OR hyp:tok:eating)` | 0.165 |
| 577 | `(((NOT pre:tok:with) AND hyp:tag:jj) OR hyp:tok:eating)` | 0.118 |
| 99 | `(((NOT hyp:tag:vbp) AND oth:overlap:overlap75) AND (NOT hyp:tok:with))` | 0.111 |
| 502 | `(((NOT pre:tok:and) AND hyp:tag:in) AND (NOT oth:overlap:overlap50))` | 0.092 |

Units chosen to span the full range of activation counts (510–5753 out of 10,000 dev examples) across the 76 non-dead neurons in the model. Runtime: **17 minutes 48 seconds** on CPU.

A diagnostic script [`nli/diag_unit1.py`](nli/diag_unit1.py) is included that loads cached activations from `preds_acts.csv` and explains why neurons with 0 activations return a `pre:tok:in / IoU=0.0` sentinel rather than a real formula.
