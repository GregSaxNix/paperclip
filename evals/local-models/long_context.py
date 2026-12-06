"""Long-document test: the multi-hop lockbox question inside a ~100K-token document.

Usage: python evals/local-models/long_context.py 131072 gemma4:12b qwen4:35b-a3b-ud-q3_k_xl ...
(first argument = context window). Records answer, time, prompt speed, and GPU share.
Writes results/<date>-long-context-<ctx>.json after each model.
"""

import json
import sys
from datetime import datetime

import run_local_eval as h


def build(n_notes):
    topics = ["roster changes", "the coffee machine", "parking permits", "the end-of-year party",
              "printer toner orders", "fire warden training", "desk bookings", "the recycling bins"]
    paras = []
    for i in range(n_notes):
        paras.append(f"Note {i + 1}: The team discussed {topics[i % 8]} again. Several people agreed the current approach "
                     f"is fine for now, and someone offered to follow up before the next meeting on item {i % 37}.")
        if i == int(n_notes * 0.07):
            paras.append(f"Note {i + 1}b: For the record, the Kirra office first opened its doors in 1998.")
        if i == int(n_notes * 0.83):
            paras.append(f"Note {i + 1}b: The storeroom key is now in the blue lockbox beside reception. Its code is the "
                         "year the Kirra office first opened.")
    return "\n".join(paras)


def main(ctx, models):
    h.NUM_CTX = ctx
    doc = build(int(ctx * 0.75 / 43))  # about 43 tokens per note; fill ~75% of the window
    out = {}
    day = datetime.now(h.BNE).strftime("%Y-%m-%d")
    for model in models:
        if h.in_blackout():
            sys.exit("Stopped: midnight booking blackout.")
        h.unload_all()
        base = h.vram_used_mib()
        try:
            r = h.chat(model, "You answer questions using only the document provided.",
                       h.section(model, "Document", doc) + "\n\nWhat is the code for the blue lockbox? Answer with the code only.",
                       think=False, temperature=0)
            ps = next((m for m in h.ollama.ps()["models"] if m["model"] == model), {})
            r.update(ok="1998" in r["content"], answer=r["content"][:80],
                     vram_delta_mib=h.vram_used_mib() - base,
                     gpu_share_pct=round(100 * ps.get("size_vram", 0) / ps["size"]) if ps.get("size") else None,
                     loaded_size_gb=round(ps.get("size", 0) / 1e9, 1))
        except Exception as e:
            r = {"ok": False, "error": repr(e)[:300]}
        out[model] = r
        print(model, {k: r.get(k) for k in ("ok", "answer", "prompt_tokens", "prompt_tps", "wall_s", "gpu_share_pct", "loaded_size_gb", "error")}, flush=True)
        (h.RESULTS / f"{day}-long-context-{ctx}.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
        h.unload_all()


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2:])
