"""
Build a fixed, reproducible sample of SNLI dev examples for the Task 7 LLM
evaluation, drawn from the SAME 10,000-example SNLI 1.0 dev set the
Bowman/LSTM model (Task 2/4) was scored on -- so the LLM and LSTM numbers
are directly comparable.

Sources (read-only; not modified, not committed to this repo):
  - <Task2 checkout>/compexp/nli/data/analysis/snli_1.0_dev.tok
        20,000 lines = 10,000 examples x (premise, hypothesis), in dev-set
        file order.
  - <Task2 checkout>/compexp/nli/data/analysis/preds/6_snli_1.0_dev.csv
        Saved output of `snli_eval.py --eval` (Task 2/4): gt, pred, correct
        for each of the same 10,000 examples, same order.

We verified the two files are aligned by inspecting example 0: tok lines 0-1
are the well-known first SNLI dev pair ("Two women are embracing while
holding to go packages." / "The sisters are hugging goodbye...", gold
"neutral"), which matches row 0 of the preds CSV (gt=neutral).

Sampling:
  - Excludes the 158 examples with gt == "UNK" (SNLI's no-consensus "-"
    gold label). Neither the LSTM classifier nor the LLM prompt used here
    has a 4th output class for "no consensus", so these can't be fairly
    judged either way; the LSTM's own eval script scores them as
    automatically wrong for the same reason.
  - random.sample with a fixed seed (42) over the remaining 9,842 examples
    for reproducibility.

Output: sample_150.csv in this folder, with columns:
    idx, premise, hypothesis, gt, lstm_pred, lstm_correct
"""

import csv
import random
from pathlib import Path

TASK2_NLI_DIR = Path(
    r"C:\Users\nellu\OneDrive\Desktop\Task 2 Neuron Expl for LLMs\compexp\nli"
)
TOK_FILE = TASK2_NLI_DIR / "data" / "analysis" / "snli_1.0_dev.tok"
PREDS_CSV = TASK2_NLI_DIR / "data" / "analysis" / "preds" / "6_snli_1.0_dev.csv"

OUT_CSV = Path(__file__).parent / "sample_150.csv"
SAMPLE_SIZE = 150
SEED = 42


def main():
    with open(TOK_FILE, "r", encoding="utf-8") as f:
        tok_lines = [line.rstrip("\n") for line in f]
    assert len(tok_lines) == 20000, f"expected 20000 tok lines, got {len(tok_lines)}"

    with open(PREDS_CSV, "r", encoding="utf-8", newline="") as f:
        preds_rows = list(csv.DictReader(f))
    assert len(preds_rows) == 10000, f"expected 10000 pred rows, got {len(preds_rows)}"

    examples = []
    for i, row in enumerate(preds_rows):
        premise = tok_lines[2 * i]
        hypothesis = tok_lines[2 * i + 1]
        gt = row["gt"]
        if gt == "UNK":
            continue  # no annotator consensus; excluded (see module docstring)
        examples.append(
            {
                "idx": i,
                "premise": premise,
                "hypothesis": hypothesis,
                "gt": gt,
                "lstm_pred": row["pred"],
                "lstm_correct": row["correct"],
            }
        )

    print(f"Eligible examples (gt != UNK): {len(examples)} / {len(preds_rows)}")

    rng = random.Random(SEED)
    sample = rng.sample(examples, SAMPLE_SIZE)
    sample.sort(key=lambda r: r["idx"])  # stable, readable ordering in the CSV

    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["idx", "premise", "hypothesis", "gt", "lstm_pred", "lstm_correct"]
        )
        writer.writeheader()
        writer.writerows(sample)

    label_counts = {}
    for r in sample:
        label_counts[r["gt"]] = label_counts.get(r["gt"], 0) + 1
    print(f"Sampled {len(sample)} examples (seed={SEED}) -> {OUT_CSV}")
    print(f"Gold label distribution in sample: {label_counts}")


if __name__ == "__main__":
    main()
