"""
Ask 9 questions (3 open-ended, 3 few-shot reasoning, 3 single-word) to a local
Open LLM (Phi-3-mini, served via Ollama) and record prompts + full responses.

Requires Ollama running locally with `phi3:mini` pulled:
    ollama pull phi3:mini
"""

import json
import time
import datetime
from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:mini"
TIMEOUT_SECONDS = 300

OUTPUT_DIR = Path(__file__).parent
RESULTS_MD = OUTPUT_DIR / "results.md"
RESULTS_JSON = OUTPUT_DIR / "results.json"

QUESTIONS = [
    {
        "id": 1,
        "category": "Open-ended",
        "prompt": (
            "Summarize the Apollo 11 moon landing mission. Include what "
            "happened, who was involved, and why it was significant."
        ),
    },
    {
        "id": 2,
        "category": "Open-ended",
        "prompt": (
            "Explain how neural networks learn from data. Describe the "
            "process in a way that would make sense to someone without a "
            "machine learning background."
        ),
    },
    {
        "id": 3,
        "category": "Open-ended",
        "prompt": (
            "Summarize the plot and main themes of George Orwell's novel "
            "'1984'."
        ),
    },
    {
        "id": 4,
        "category": "Few-shot reasoning",
        "prompt": (
            "Classify the tone of each sentence as Positive, Negative, or "
            "Neutral. Briefly explain your reasoning in one sentence.\n\n"
            'Sentence: "I absolutely loved the concert last night, it was '
            'the best show I\'ve ever seen!"\n'
            "Tone: Positive\n"
            "Reasoning: The speaker expresses strong enthusiasm and "
            "satisfaction.\n\n"
            'Sentence: "The customer service was slow and the staff were '
            'rude."\n'
            "Tone: Negative\n"
            "Reasoning: The speaker describes a frustrating, unsatisfactory "
            "experience.\n\n"
            'Sentence: "The train arrives at 9am and departs at 9:15am."\n'
            "Tone: Neutral\n"
            "Reasoning: The sentence states a fact without any emotional "
            "language.\n\n"
            'Sentence: "Honestly, I don\'t know how I feel about the new '
            'policy - it has some good points but also some real '
            'drawbacks."\n'
            "Tone:"
        ),
    },
    {
        "id": 5,
        "category": "Few-shot reasoning",
        "prompt": (
            "Solve each analogy in the form 'A is to B as C is to ?'. Give "
            "the answer and one sentence explaining the relationship.\n\n"
            "Hot is to Cold as Up is to Down. (relationship: opposites)\n"
            "Doctor is to Hospital as Teacher is to School. (relationship: "
            "worker to workplace)\n"
            "Paw is to Cat as Hoof is to Horse. (relationship: body part to "
            "owning animal)\n\n"
            "Author is to Book as Composer is to ?"
        ),
    },
    {
        "id": 6,
        "category": "Few-shot reasoning",
        "prompt": (
            "Given a Premise and a Hypothesis, determine whether the "
            "Hypothesis is an Entailment (definitely true given the "
            "premise), a Contradiction (definitely false given the "
            "premise), or Neutral (could be true or false). Briefly justify "
            "your answer.\n\n"
            'Premise: "A man is playing guitar on stage."\n'
            'Hypothesis: "A man is performing music."\n'
            "Label: Entailment\n\n"
            'Premise: "A woman is sleeping on a couch."\n'
            'Hypothesis: "A woman is running a marathon."\n'
            "Label: Contradiction\n\n"
            'Premise: "Two children are playing in a park."\n'
            'Hypothesis: "The children are playing soccer."\n'
            "Label: Neutral\n\n"
            'Premise: "A chef is chopping vegetables in a busy kitchen."\n'
            'Hypothesis: "Someone is preparing food."\n'
            "Label:"
        ),
    },
    {
        "id": 7,
        "category": "Single-word",
        "prompt": (
            "All mammals are warm-blooded. A whale is a mammal. Therefore, "
            "a whale is warm-blooded. True or False? Answer with exactly "
            "one word."
        ),
    },
    {
        "id": 8,
        "category": "Single-word",
        "prompt": (
            "If it takes 5 machines 5 minutes to make 5 widgets, how many "
            "minutes would it take 100 machines to make 100 widgets? "
            "Answer with only a number."
        ),
    },
    {
        "id": 9,
        "category": "Single-word",
        "prompt": (
            "What is the chemical element with the atomic number 79? "
            "Answer with exactly one word."
        ),
    },
]


def ask(prompt: str) -> dict:
    start = time.monotonic()
    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False},
        timeout=TIMEOUT_SECONDS,
    )
    elapsed = time.monotonic() - start
    response.raise_for_status()
    data = response.json()
    return {
        "response_text": data.get("response", "").strip(),
        "elapsed_seconds": round(elapsed, 2),
        "eval_count": data.get("eval_count"),
        "eval_duration_ns": data.get("eval_duration"),
    }


def main() -> None:
    results = []
    print(f"Model: {MODEL}")
    print(f"Ollama endpoint: {OLLAMA_URL}")
    print(f"Questions to ask: {len(QUESTIONS)}\n")

    for q in QUESTIONS:
        print(f"[{q['id']}/9] ({q['category']}) asking...")
        try:
            result = ask(q["prompt"])
            print(f"    done in {result['elapsed_seconds']}s")
        except requests.exceptions.ConnectionError as exc:
            print(f"    ERROR: could not connect to Ollama: {exc}")
            result = {
                "response_text": None,
                "elapsed_seconds": None,
                "error": f"ConnectionError: {exc}",
            }
        except requests.exceptions.Timeout as exc:
            print(f"    ERROR: request timed out: {exc}")
            result = {
                "response_text": None,
                "elapsed_seconds": None,
                "error": f"Timeout: {exc}",
            }
        except requests.exceptions.HTTPError as exc:
            print(f"    ERROR: HTTP error from Ollama: {exc}")
            result = {
                "response_text": None,
                "elapsed_seconds": None,
                "error": f"HTTPError: {exc}",
            }

        results.append({**q, **result})

    write_json(results)
    write_markdown(results)
    print(f"\nResults written to:\n  {RESULTS_JSON}\n  {RESULTS_MD}")


def write_json(results: list) -> None:
    payload = {
        "model": MODEL,
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "results": results,
    }
    RESULTS_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_markdown(results: list) -> None:
    lines = [
        "# LLM Question Results",
        "",
        f"- **Model:** {MODEL} (served via Ollama, CPU-only)",
        f"- **Generated:** {datetime.datetime.now().isoformat(timespec='seconds')}",
        "",
        "---",
        "",
    ]
    for r in results:
        lines.append(f"## Question {r['id']} — {r['category']}")
        lines.append("")
        lines.append("**Prompt:**")
        lines.append("```")
        lines.append(r["prompt"])
        lines.append("```")
        lines.append("")
        if r.get("error"):
            lines.append(f"**Error:** {r['error']}")
        else:
            lines.append("**Response:**")
            lines.append("```")
            lines.append(r["response_text"])
            lines.append("```")
            lines.append("")
            lines.append(f"**Time taken:** {r['elapsed_seconds']} s")
        lines.append("")
        lines.append("---")
        lines.append("")

    RESULTS_MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
