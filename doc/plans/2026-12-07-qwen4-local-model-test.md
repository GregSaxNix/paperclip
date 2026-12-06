# Qwen4-35B-A3B local model test (6 to 7 December 2026)

Requested by Greg on 6 December 2026: should Alibaba's Qwen4-35B-A3B (open-weight MoE, 35B total, about 3B active per token, released early December 2026) join the local lineup on the RTX 4090?

## Outcome

**Not kept.** Greg decided on 7 December 2026 that Qwen4 does not bring enough benefit. Both builds and the downloaded files were removed the same day (`ollama rm`, and `D:\models\qwen4-gguf` deleted). The installed lineup is unchanged. The test set stays in `evals/local-models/` for the next review.

## Verdict

- **Quality:** on our offline task types it ties the current local models. Every model scored at or near full marks, so the test cannot show the "beats Qwen3.8-27B" claim. It did not find a task where Qwen4 is better.
- **Where it is better:** it thinks far less before answering. The 16 hard maths questions took 45 seconds (3-bit) against 103 seconds for qwen3.8:27b, 288 seconds for gemma4:26b and 1,790 seconds for gemma4:12b, with the same scores. It also read a 97,000-token document faster than qwen3.8:27b and gemma4:26b.
- **Which build:** the 3-bit Unsloth build (`qwen4:35b-a3b-ud-q3_k_xl`) is the one to use. It fits on the card and runs faster than Ollama's Q4 build, with the same results. The Q4 build (`qwen4:35b-a3b-q4_K_M`, 36 GB) spills into main memory, takes 104 seconds to load and is slower.
- **Recommendation:** keep `gemma4:12b` as the everyday default and keep Doc and Freud on `gemma4:26b`. Qwen4 3-bit is a candidate to replace `qwen3.8:27b` in the coding and agent slot, which takes the same room on the card. Try it first on one real job (YouTube Brain enrichment uses `qwen3.8:27b`) before changing any pins. Swapping pins, and removing the Q4 build or qwen3.8:27b, wait for Greg's OK.

## Hardware and setup

- RTX 4090 (24 GB), 64 GB RAM, Ollama 0.40.21 (updated from 0.40.19 on 6 December 2026; Qwen4 needs it).
- Qwen4 stores an 11.5 GB n-gram lookup table ("engram") in each build. It only needs system RAM, not the graphics card, so the part that needs the card is about 23.7 GB at Q4 and 19.4 GB at 3-bit (UD-Q3_K_XL).
- Ollama's library has only `q4_K_M` (36 GB), `nvfp4` (Apple MLX) and `bf16`. Smaller builds come from [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) as two-part files. `ollama pull hf.co/...` refuses split files, but `ollama create` accepts a folder holding both parts. The Modelfile is `D:\models\qwen4-q3-modelfile\Modelfile`, which copies the `RENDERER qwen4`, `PARSER qwen4` and sampling settings from Ollama's official build. Files: `D:\models\qwen4-gguf\`.
- The 3-bit build has no image input (the image projector file was not added). The official Q4 build has it.

## Results

Test set: [evals/local-models/](../../evals/local-models/README.md). Raw results: `evals/local-models/results/`. Context window 32K for the main set.

| | gemma4:12b (default) | gemma4:26b | qwen3.8:27b | Qwen4 Q4 (Ollama) | Qwen4 3-bit (Unsloth) |
|---|---|---|---|---|---|
| Main set, 8 tasks (average) | 0.96 | 0.97 | 0.88 | 0.72 | 0.97 |
| Easy code, passes of 4 | 4 | 4 | 4 | 3 | 4 |
| Hard code, passes of 4 | 4 | 4 | 3 | 3 | 3 |
| Hard maths, 16 answers | 16 | 16 | 16 | 16 | 15 |
| Hard maths, total time | 1,790 s | 288 s | 103 s | 66 s | 45 s |
| Writing speed (tokens/s) | about 95 | about 250 | about 115 | about 90 | about 130 |
| Reading speed, short prompts (tokens/s) | about 2,400 | about 2,700 | about 700 | about 500 | about 700 |
| 97,000-token document, correct and time | yes, 33 s | yes, 239 s | yes, 150 s | yes, 97 s | yes, 67 s |
| Graphics memory at 32K context | about 11 GB | about 20 GB | about 20 GB | 20.4 GB plus about 16 GB in main memory | about 21 GB plus the 11.5 GB table in main memory |
| First load | 12 to 19 s | 22 s | 21 s | 104 s | 29 s |

Notes:
- The Q4 main-set score of 0.72 is two code failures on its first try (a month table off by one, and "pm" hours not moved to the afternoon). Its repeats passed 3 of 3, so the code rows count all four tries.
- The 3-bit hard-maths miss was "smallest n with n! divisible by 10^6" (answered 10, correct 25).
- Summaries: every model except qwen3.8:27b went slightly over the 110-word limit. All kept every fact.
- At 128K context the 3-bit build no longer fits on the card (49 per cent on the card) but still answered in 67 seconds.

## Limits of this test

- One machine, one run of the main set, two to four runs of the code and maths items. Scores near the ceiling cannot separate the models; a harder set (multi-file code, agent tool use, long reasoning in English) is needed for that.
- Qwen's own chart (beats Qwen3.8-27B on 10 of 12 benchmarks) is still unverified by us.
