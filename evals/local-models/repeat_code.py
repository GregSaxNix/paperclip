"""Repeat the two code tasks several times per model, since one sample is noisy.

Usage: python evals/local-models/repeat_code.py 3 gemma4:12b qwen3.8:27b ...
Writes results/<date>-code-repeats.json.
"""

import json
import sys
from datetime import datetime

import run_local_eval as h


def main(n, models):
    out = {}
    for model in models:
        h.unload_all()
        out[model] = {"code": [], "code_hard": []}
        for i in range(n):
            for name, task, tests in (("code", h.CODE_TASK, h.CODE_TESTS), ("code_hard", h.CODE_TASK_2, h.CODE_TESTS_2)):
                if h.in_blackout():
                    sys.exit("Stopped: midnight booking blackout.")
                r = h.t_code(model, task, tests)
                out[model][name].append({"pass": r["score"] == 1.0, "wall_s": r["wall_s"], "gen_tps": r["gen_tps"],
                                         "error": r["detail"]["error"][-200:]})
                print(model, name, i + 1, r["score"], flush=True)
        h.unload_all()
    day = datetime.now(h.BNE).strftime("%Y-%m-%d")
    (h.RESULTS / f"{day}-code-repeats.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    for m, d in out.items():
        print(m, {k: f"{sum(x['pass'] for x in v)}/{len(v)}" for k, v in d.items()})


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2:])
