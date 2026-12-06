# Local model test set (RTX 4090, Ollama)

A repeatable test for candidate local models, so the quarterly local-model review (see MODEL-RESEARCH.md, Update Schedule) and one-off checks compare like with like. First used 6 to 7 December 2026 for Qwen4-35B-A3B: [doc/plans/2026-12-07-qwen4-local-model-test.md](../../doc/plans/2026-12-07-qwen4-local-model-test.md).

## Scripts

| Script | What it does |
|---|---|
| `run_local_eval.py <models...>` | Main set, 8 auto-scored tasks: job-ad JSON extraction, YouTube title categories, meeting summary, two code tasks (run against tests), 8 maths word problems, a 16K-token two-step document question, an Australian English email. Records speed, load time and memory. |
| `repeat_code.py <n> <models...>` | Repeats both code tasks n times (one try is too noisy). |
| `hard_reasoning.py <n> <models...>` | 8 harder maths items, n times each, thinking on. Records total time. |
| `long_context.py <ctx> <models...>` | Two-step question inside a document filling about 75 per cent of the context window (131072 gives about 97K tokens). |

Run from this folder, for example `python run_local_eval.py gemma4:12b qwen4:35b-a3b-ud-q3_k_xl`. Results go to `results/`.

## Rules built in

- Prompts follow MODEL-PROMPTING-GUIDELINES.md: real system message, JSON enforced with Ollama's `format` schema, temperature 0 for schema tasks, thinking off for simple tasks and on for code and maths. Qwen models get `###` delimiters; others get markdown headings with XML tags.
- Every script stops itself between 11:29 pm and 12:10 am Brisbane (midnight booking blackout).
- The scripts unload every loaded Ollama model before each test, so do not run them while a live local job needs Ollama.
- `OLLAMA_HOST` on this PC is `0.0.0.0` (the server's listen address), which the Python client cannot dial, so the scripts connect to `127.0.0.1:11434`.
- Test data is made up; no candidate, client or health data.

## Known limits

Most current local models score at or near full marks on the main set, so it mainly separates them on speed and memory. Add harder items (multi-file code, tool use) when quality needs separating.
