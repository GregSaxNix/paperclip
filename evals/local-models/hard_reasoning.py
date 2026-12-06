"""Harder reasoning items (thinking on), to separate models that all pass the main set.

Usage: python evals/local-models/hard_reasoning.py 2 gemma4:12b qwen3.8:27b ...
(first argument = repeats per item). Writes results/<date>-hard-reasoning.json.
"""

import json
import sys
from datetime import datetime

import run_local_eval as h

HARD = [
    ("How many trailing zeros does 125! (125 factorial) have?", 31),
    ("How many integers from 1 to 1000 inclusive are divisible by 3 or by 5, but not by 15?", 401),
    ("What is the sum of all positive divisors of 360, including 1 and 360?", 1170),
    ("How many days are there from 26 January 1988 to 6 December 2026? Count the end date but not the start date.", 14194),
    ("In how many ways can a 2 by 10 board be completely tiled with 1 by 2 dominoes?", 89),
    ("A path goes from (0,0) to (6,6) using only steps right (1,0) or up (0,1), and it may touch but never go above "
     "the line y = x. How many such paths are there?", 132),
    ("What is the smallest positive integer n such that n! is divisible by 10^6?", 25),
    ("Three people check into a motel room that costs $30 and each pays $10. The clerk realises the room was only $25 "
     "and gives $5 to the porter to return. The porter keeps $2 and gives each guest $1 back. How many dollars in total "
     "did the guests end up paying, including what the porter kept?", 27),
]


def main(n, models):
    schema = {"type": "object", "properties": {"answer": {"type": "number"}}, "required": ["answer"]}
    out = {}
    day = datetime.now(h.BNE).strftime("%Y-%m-%d")
    for model in models:
        h.unload_all()
        rows = []
        for i in range(n):
            for q, gold in HARD:
                if h.in_blackout():
                    sys.exit("Stopped: midnight booking blackout.")
                r = h.chat(model, "You solve maths problems carefully. Work it out, then give only the final number as JSON.",
                           h.section(model, "Problem", q) + "\n\nReturn JSON with the final numeric answer.",
                           think=True, fmt=schema)
                try:
                    ans = json.loads(r["content"])["answer"]
                    ok = abs(float(ans) - gold) < 0.51
                except Exception:
                    ans, ok = None, False
                rows.append({"q": q[:40], "answer": ans, "gold": gold, "ok": ok, "wall_s": r["wall_s"],
                             "tokens": r["eval_count"], "gen_tps": r["gen_tps"]})
                print(model, q[:30], ans, ok, flush=True)
        h.unload_all()
        out[model] = {"correct": sum(x["ok"] for x in rows), "of": len(rows),
                      "total_wall_s": round(sum(x["wall_s"] for x in rows)), "rows": rows}
        (h.RESULTS / f"{day}-hard-reasoning.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    for m, d in out.items():
        print(m, f"{d['correct']}/{d['of']}", f"{d['total_wall_s']}s")


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2:])
