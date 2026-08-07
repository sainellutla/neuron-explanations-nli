"""
Task 7: Evaluate the Open LLM from Task 6 (Phi-3-mini, served locally via
Ollama) on the SNLI NLI task, using the same 150-example sample of the SNLI
dev set built by data/build_sample.py (drawn from the same 10,000-example
dev set the Bowman/LSTM model from Task 2/4 was scored on).

Prompting strategy: reuse the exact few-shot NLI template from Task 6,
question 6 (task6-llm-questions/ask_llm.py) -- 3 fixed premise/hypothesis/
label exemplars, then the new premise/hypothesis pair, expecting a label.

Output forcing / parsing strategy:
  1. Primary: call Ollama's /api/generate with a JSON-schema `format` that
     constrains the response to {"label": "entailment"|"contradiction"|"neutral"}.
     This uses Ollama's grammar-constrained decoding so the model cannot
     emit a token outside the 3 valid labels for the schema's enum field.
  2. Fallback: if the API call errors, times out, or the returned text
     isn't valid JSON matching the schema, fall back to a case-insensitive
     regex search of the raw response text for the first occurrence of
     "entailment" / "contradiction" / "neutral".
  3. If neither succeeds, the example is logged as a parse failure and
     scored as incorrect.

Every prompt, raw response, parsed label, and correctness is saved to
results.json / results.md for inspection, matching the Task 6 output style.
"""

import csv
import json
import re
import time
import datetime
from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:mini"
TIMEOUT_SECONDS = 120

OUTPUT_DIR = Path(__file__).parent
SAMPLE_CSV = OUTPUT_DIR / "data" / "sample_150.csv"
RESULTS_JSON = OUTPUT_DIR / "results.json"
RESULTS_MD = OUTPUT_DIR / "results.md"

LABELS = ["entailment", "contradiction", "neutral"]

LABEL_SCHEMA = {
    "type": "object",
    "properties": {"label": {"type": "string", "enum": LABELS}},
    "required": ["label"],
}

# Same 3 few-shot exemplars as Task 6, task6-llm-questions/ask_llm.py, question 6.
FEWSHOT_PREFIX = (
    "Given a Premise and a Hypothesis, determine whether the Hypothesis is "
    "an Entailment (definitely true given the premise), a Contradiction "
    "(definitely false given the premise), or Neutral (could be true or "
    "false).\n\n"
    'Premise: "A man is playing guitar on stage."\n'
    'Hypothesis: "A man is performing music."\n'
    "Label: Entailment\n\n"
    'Premise: "A woman is sleeping on a couch."\n'
    'Hypothesis: "A woman is running a marathon."\n'
    "Label: Contradiction\n\n"
    'Premise: "Two children are playing in a park."\n'
    'Hypothesis: "The children are playing soccer."\n'
    "Label: Neutral\n\n"
)


def build_prompt(premise: str, hypothesis: str) -> str:
    return (
        FEWSHOT_PREFIX
        + f'Premise: "{premise}"\n'
        + f'Hypothesis: "{hypothesis}"\n'
        + "Label:"
    )


def parse_label_regex(text: str):
    """Fallback: first occurrence of a valid label word in the raw text."""
    if not text:
        return None
    lowered = text.lower()
    positions = {}
    for label in LABELS:
        idx = lowered.find(label)
        if idx != -1:
            positions[label] = idx
    if not positions:
        return None
    return min(positions, key=positions.get)


def ask(premise: str, hypothesis: str) -> dict:
    prompt = build_prompt(premise, hypothesis)
    start = time.monotonic()
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": LABEL_SCHEMA,
        },
        timeout=TIMEOUT_SECONDS,
    )
    elapsed = time.monotonic() - start
    response.raise_for_status()
    data = response.json()
    raw_text = data.get("response", "").strip()

    parsed_label = None
    parse_method = None
    parse_note = ""

    try:
        obj = json.loads(raw_text)
        candidate = obj.get("label", "")
        candidate_norm = str(candidate).strip().lower()
        if candidate_norm in LABELS:
            parsed_label = candidate_norm
            parse_method = "json_schema"
        else:
            parse_note = f"JSON parsed but label value invalid: {candidate!r}"
    except (json.JSONDecodeError, AttributeError, TypeError) as exc:
        parse_note = f"JSON parse failed ({exc}); used regex fallback"

    if parsed_label is None:
        fallback = parse_label_regex(raw_text)
        if fallback is not None:
            parsed_label = fallback
            parse_method = "regex_fallback"
        else:
            parse_method = "PARSE_FAILURE"
            if not parse_note:
                parse_note = "No valid label found via JSON or regex fallback"

    return {
        "prompt": prompt,
        "raw_response": raw_text,
        "parsed_label": parsed_label,
        "parse_method": parse_method,
        "parse_note": parse_note,
        "elapsed_seconds": round(elapsed, 2),
    }


def main():
    with open(SAMPLE_CSV, "r", encoding="utf-8", newline="") as f:
        sample = list(csv.DictReader(f))

    print(f"Model: {MODEL}")
    print(f"Ollama endpoint: {OLLAMA_URL}")
    print(f"Examples to evaluate: {len(sample)}\n")

    results = []
    n_correct = 0
    n_parse_failures = 0
    n_regex_fallback = 0
    n_errors = 0

    for i, row in enumerate(sample, start=1):
        idx = row["idx"]
        gt = row["gt"]
        premise = row["premise"]
        hypothesis = row["hypothesis"]

        print(f"[{i}/{len(sample)}] (dev idx {idx}, gt={gt}) asking...", end=" ")
        try:
            result = ask(premise, hypothesis)
            correct = result["parsed_label"] == gt
            if result["parse_method"] == "regex_fallback":
                n_regex_fallback += 1
            if result["parse_method"] == "PARSE_FAILURE":
                n_parse_failures += 1
            if correct:
                n_correct += 1
            print(
                f"pred={result['parsed_label']} "
                f"({'correct' if correct else 'WRONG'}, "
                f"{result['parse_method']}, {result['elapsed_seconds']}s)"
            )
        except requests.exceptions.RequestException as exc:
            n_errors += 1
            correct = False
            result = {
                "prompt": build_prompt(premise, hypothesis),
                "raw_response": None,
                "parsed_label": None,
                "parse_method": "REQUEST_ERROR",
                "parse_note": f"{type(exc).__name__}: {exc}",
                "elapsed_seconds": None,
            }
            print(f"ERROR: {exc}")

        results.append(
            {
                "dev_idx": idx,
                "premise": premise,
                "hypothesis": hypothesis,
                "gt": gt,
                "lstm_pred": row["lstm_pred"],
                "lstm_correct": row["lstm_correct"],
                **result,
                "correct": correct,
            }
        )

    accuracy = n_correct / len(sample)

    print("\n" + "=" * 60)
    print(f"LLM accuracy on {len(sample)} sampled dev examples: {accuracy:.4f} ({n_correct}/{len(sample)})")
    print(f"Parse failures (counted as incorrect): {n_parse_failures}")
    print(f"Regex-fallback parses (JSON path failed, recovered): {n_regex_fallback}")
    print(f"Request errors (counted as incorrect): {n_errors}")
    print("=" * 60)

    summary = {
        "model": MODEL,
        "n_examples": len(sample),
        "n_correct": n_correct,
        "accuracy": accuracy,
        "n_parse_failures": n_parse_failures,
        "n_regex_fallback": n_regex_fallback,
        "n_request_errors": n_errors,
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
    }

    write_json(summary, results)
    write_markdown(summary, results)
    print(f"\nResults written to:\n  {RESULTS_JSON}\n  {RESULTS_MD}")


def write_json(summary: dict, results: list) -> None:
    payload = {"summary": summary, "results": results}
    RESULTS_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_markdown(summary: dict, results: list) -> None:
    lines = [
        "# Task 7 LLM NLI Evaluation Results",
        "",
        f"- **Model:** {summary['model']} (served via Ollama, CPU-only)",
        f"- **Examples:** {summary['n_examples']}",
        f"- **Accuracy:** {summary['accuracy']:.4f} ({summary['n_correct']}/{summary['n_examples']})",
        f"- **Parse failures (scored incorrect):** {summary['n_parse_failures']}",
        f"- **Regex-fallback parses:** {summary['n_regex_fallback']}",
        f"- **Request errors (scored incorrect):** {summary['n_request_errors']}",
        f"- **Generated:** {summary['generated_at']}",
        "",
        "---",
        "",
    ]
    for r in results:
        lines.append(f"## Dev idx {r['dev_idx']} — gt={r['gt']}")
        lines.append("")
        lines.append(f"**Premise:** {r['premise']}")
        lines.append(f"**Hypothesis:** {r['hypothesis']}")
        lines.append("")
        lines.append(f"**Raw LLM response:** `{r['raw_response']}`")
        lines.append(
            f"**Parsed label:** {r['parsed_label']} "
            f"(method: {r['parse_method']}) "
            f"-> {'CORRECT' if r['correct'] else 'WRONG'}"
        )
        if r.get("parse_note"):
            lines.append(f"**Parse note:** {r['parse_note']}")
        lines.append(
            f"**LSTM prediction (reference):** {r['lstm_pred']} "
            f"({'correct' if str(r['lstm_correct']) == 'True' else 'wrong'})"
        )
        if r.get("elapsed_seconds") is not None:
            lines.append(f"**Time taken:** {r['elapsed_seconds']} s")
        lines.append("")
        lines.append("---")
        lines.append("")

    RESULTS_MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
