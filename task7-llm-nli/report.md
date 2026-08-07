> **DRAFT — for review.** Not final. Please confirm this reflects what actually
> happened before it is committed.

# Task 7 — Open LLMs on NLI: Report

## Reference accuracy: Bowman/LSTM model (Task 2/4)

- **Source:** `data/analysis/preds/6_snli_1.0_dev.csv` in the Task 2 checkout
  (`compexp/nli/`) — the saved output of `code/snli_eval.py --eval`, the same
  eval script used in Task 2/4, run on the full **SNLI 1.0 dev set (10,000
  examples)** against the trained Bowman LSTM checkpoint (`models/bowman_snli/6.pth`).
- This file was already saved from a prior run, so it was reused rather than
  re-executed (the raw SNLI dataset files needed to re-run the script from
  scratch were not present in the local checkout).
- **Reference accuracy: 77.53%** (7,753/10,000), which is exactly what
  `snli_eval.py` itself computes and would print as `Val acc: 0.775`.
- Caveat: 158 of the 10,000 dev examples have gold label `-` (no annotator
  consensus, a standard SNLI artifact); the eval script counts these as
  automatically wrong since they don't match any of the model's 3 output
  classes. Excluding them, accuracy on the 9,842 labeled examples is 78.77%.
  77.53% is reported as the primary reference figure since it is the number
  the original pipeline directly produces.

## LLM evaluation setup

- **Model:** Phi-3-mini (3.8B, Q4_0 quantization), served locally via Ollama
  (`phi3:mini`), same setup as Task 6. CPU-only inference (no GPU).
- **Sample:** 150 examples drawn from the same 10,000-example SNLI dev set the
  LSTM was scored on (excluding the 158 no-consensus examples, for the same
  reason the LSTM's own eval excludes them — the LLM has no 4th class to
  output for "no consensus" either). Fixed random seed (42) for
  reproducibility. Sample composition: 46 entailment / 53 contradiction / 51
  neutral gold labels.
- **Prompting strategy:** Reused the exact few-shot NLI prompt template from
  Task 6 (question 6 in `task6-llm-questions/ask_llm.py`) — 3 fixed
  premise/hypothesis/label exemplars followed by the new pair, ending in
  `Label:`.
- **Result:** **LLM accuracy: 76.00%** (114/150).

## Problems faced and solutions adopted

This section is the core of the deliverable — every real issue encountered
while getting a usable accuracy number out of the LLM, and what was done
about it.

### 1. LLMs don't naturally emit a clean 3-way classification label
Unlike the LSTM's classifier head, which outputs exactly one of 3 fixed
classes by construction, an LLM's raw text completion can contain anything —
extra prose, hedging, a restated question, multiple candidate labels, or a
label spelled/capitalized inconsistently. This was flagged as the expected
main risk going in, based directly on an observation from Task 6: when asked
to "answer with exactly one word," Phi-3-mini did not reliably comply (e.g.
appending explanatory text after a direct answer).

**Solution:** Used Ollama's structured-output feature — the `format` field
of the `/api/generate` request — with a JSON Schema constraining the
response to `{"label": "entailment" | "contradiction" | "neutral"}`. This
applies grammar-constrained decoding on the Ollama server side, so the model
is not free to generate tokens outside the schema; it cannot emit a 4th
label or extra prose in the constrained field. This was verified in a
smoke test before the full run and held up perfectly across all 150 calls
in the full run.

### 2. Output parsing robustness (defense in depth)
Even with schema-constrained decoding, the returned string still had to be
parsed as JSON and validated, since a schema constraint is not a formal
guarantee against every possible malformed or truncated response (e.g. from
a request timeout mid-generation).

**Solution:** A two-stage parser was built:
  1. Primary: `json.loads()` the response, extract the `label` field, and
     verify it's exactly one of the 3 valid strings.
  2. Fallback: if JSON parsing fails or the label value is invalid, fall
     back to a case-insensitive regex search of the raw text for the first
     occurrence of "entailment" / "contradiction" / "neutral".
  3. If neither succeeds, the example is logged as a **parse failure** and
     scored as incorrect (the same convention the LSTM's own eval script
     uses for its no-consensus examples — an unparseable answer is not a
     free pass).

**Outcome:** In the actual 150-example run, the primary JSON path succeeded
on all 150/150 calls. Zero fallback parses, zero parse failures, zero
request errors were needed. The defense-in-depth logic did not end up being
exercised in this run, but is left in place since it is a small amount of
code guarding against real failure modes (timeouts, malformed output) that
did not happen to occur here.

### 3. Stdout buffering hid live progress during the run
The evaluation script's stdout was redirected to a log file for a
long-running background job. Python fully buffers stdout when it is piped to
a file rather than a live terminal, so progress lines only appeared in the
log in large batches instead of incrementally — meaning progress could not
be monitored in real time during the ~17-minute run. This did not affect
correctness (all 150 examples still completed and were logged), only
visibility into progress while it was running.

**Solution / lesson for next time:** run with `python -u` (or set
`PYTHONUNBUFFERED=1`) for long-running scripts writing to a redirected log,
so progress is visible incrementally.

## Reference vs. LLM accuracy

| Model | Accuracy | N | Notes |
|---|---|---|---|
| Bowman/LSTM (Task 2/4) | 77.53% | 10,000 (full SNLI dev) | Reused saved eval output |
| Bowman/LSTM (known-label subset) | 78.77% | 9,842 | Excludes 158 no-consensus examples |
| Phi-3-mini via Ollama, few-shot + JSON-schema forcing | 76.00% | 150 | Sampled from the same dev set, same 158 exclusions |

The few-shot-prompted, schema-constrained LLM came within ~1–3 points of the
purpose-trained LSTM classifier's accuracy on the same NLI task, despite
having no task-specific training.

## Commit reference

_(To be filled in after commit — link to the specific commit(s) for this task.)_
