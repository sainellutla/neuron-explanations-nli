# Task 6 — Querying an Open LLM: Report

## Setup

- **Model:** Phi-3-mini (3.8B, Q4 quantization via Ollama, tag `phi3:mini`)
- **Hardware:** Windows 11, Intel i7-1355U (10 cores/12 threads), 16GB RAM, no GPU — CPU-only inference
- **Interface:** Python script (`ask_llm.py`) calling Ollama's local HTTP API (`/api/generate`)

## Challenges and Solutions

1. **Ollama not on PATH after install.** The winget install placed `ollama.exe`
   under `%LOCALAPPDATA%\Programs\Ollama\` but the current shell session didn't
   pick up the updated PATH. Solved by referencing the executable's full path
   for the session rather than restarting the machine.
2. **Low free RAM at the start.** Only ~1.76GB was free out of 15.7GB total
   before starting (other applications were using the rest). Phi-3-mini's
   ~2.2GB quantized weights plus runtime overhead worked fine once confirmed
   with a test prompt, but this is worth watching on a 16GB machine if other
   memory-heavy applications are running at the same time.
3. **Long latency on open-ended questions.** The 3 open-ended prompts took
   99–191 seconds each on CPU (vs. 4–38 seconds for the shorter-answer
   prompts), since generation time scales with output length. Total run time
   for all 9 questions was about 9 minutes. No special fix needed beyond
   patience/timeouts — the script sets a 300s timeout per request.
4. **Model doesn't reliably follow "answer in one word" instructions.**
   For the single-word category, the model sometimes appended explanation
   after the direct answer (e.g., "True." followed by a paragraph; "5 minutes"
   instead of "5"). This is a known instruction-following limitation of
   smaller models — no code fix applied, since the point of this task was to
   observe raw model behavior, not to post-process/clean it.
5. **Few-shot prompts sometimes triggered unwanted continuation.** Because the
   Ollama `/api/generate` endpoint is a raw text-completion API (no explicit
   "stop after this answer" boundary), the model would occasionally keep
   generating additional invented example pairs in the same format after
   answering the actual new instance. Left as-is in the results, since it's
   a genuine observation about the model's behavior in a plain few-shot
   prompt format.

## Example Commentary (one per question type)

### Open-ended — Question 1 (Apollo 11 summary)

> *Prompt:* "Summarize the Apollo 11 moon landing mission. Include what
> happened, who was involved, and why it was significant."

**Assessment:** Mixed quality. The response gets the broad strokes
right — Armstrong and Aldrin walking on the Moon while Collins orbited, the
Space Race context, the famous "one small step" quote, and the general
significance. But it also **hallucinates crew details with confident,
specific-sounding wording**: it names "Lovell and Magnus (Flight Engineer)"
as part of the launch crew and lists "John Young, David Scott, Richard
Gordon" as the backup crew — none of this matches the real Apollo 11 crew
(Armstrong, Aldrin, Collins) or its actual backup crew (Lovell, Anders,
Haise). This is a fairly clear example of a small model producing fluent,
plausible-sounding but factually wrong specifics inside an otherwise
reasonable summary — arguably a "bad" example because the errors are
non-obvious to a reader unfamiliar with the mission's real crew roster.

### Few-shot reasoning — Question 5 (analogy: "Author is to Book as Composer is to ?")

> *Prompt:* rule + 3 worked examples, then "Author is to Book as Composer is
> to ?"

**Assessment:** Bad example. The correct answer is "Music" (a
composer creates music, as an author creates a book). Instead, the model
produced an incoherent response: *"Music is to Author as Music is to Book
because..."* — it garbles the analogy direction, repeats "Music" on both
sides of a malformed restatement, and never clearly states a single answer
in the format demonstrated by the three examples. This suggests the model
struggled to maintain the exact "A is to B as C is to ?" structural pattern
from the few-shot examples, even though the underlying relationship (creator
→ creation) is simple.

### Single-word — Question 8 (widgets riddle)

> *Prompt:* "If it takes 5 machines 5 minutes to make 5 widgets, how many
> minutes would it take 100 machines to make 100 widgets? Answer with only a
> number."

**Assessment:** Good example. This is a classic riddle designed to
bait a naive "100 minutes" answer; the model correctly reasoned that the
rate is unchanged (each machine independently takes 5 minutes regardless of
how many machines run in parallel) and answered "5 minutes." The only flaw
is minor instruction-following slippage — it added the word "minutes" when
asked for "only a number" — but the reasoning itself was correct, which is
the more meaningful signal for this question type.

## Commit Reference

_(To be filled in after commit — link to the specific commit(s) for this task.)_
