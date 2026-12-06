"""Local model test set for the RTX 4090 (Ollama).

Runs the same seven offline-work tasks on each model and scores them
automatically, so local models can be compared like for like.

Usage:
  python evals/local-models/run_local_eval.py gemma4:12b qwen3.8:27b qwen4:35b-a3b-q4_K_M

Results go to evals/local-models/results/<date>-<model>.json and a summary
table is printed. Prompts follow MODEL-PROMPTING-GUIDELINES.md: a real system
message, JSON enforced with Ollama's `format` schema, temperature 0 for
schema tasks, thinking off for simple tasks and on for reasoning and code.
Qwen models get `###` section delimiters; Gemma and others get markdown
headings with XML tags around pasted text.

Does not run between 11:29 pm and 12:10 am Brisbane (midnight booking).
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import ollama as _ollama

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
BNE = ZoneInfo("Australia/Brisbane")
NUM_CTX = 32768
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
# OLLAMA_HOST is 0.0.0.0 on this PC (server bind address), which the client cannot dial.
ollama = _ollama.Client(host="http://127.0.0.1:11434", timeout=1800)


def in_blackout() -> bool:
    now = datetime.now(BNE)
    return (now.hour == 23 and now.minute >= 29) or (now.hour == 0 and now.minute <= 10)


def is_qwen(model: str) -> bool:
    return model.lower().startswith("qwen")


def section(model: str, title: str, body: str) -> str:
    if is_qwen(model):
        return f"### {title}\n{body}\n###"
    return f"## {title}\n<{title.lower().replace(' ', '_')}>\n{body}\n</{title.lower().replace(' ', '_')}>"


def vram_used_mib() -> int:
    out = subprocess.run(
        ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
        capture_output=True, text=True, creationflags=NO_WINDOW,
    ).stdout.strip()
    return int(out.splitlines()[0]) if out else -1


# ---------------------------------------------------------------- tasks

JOB_AD = """Shine Recruitment is hiring a Senior Payroll Officer for a not-for-profit client in Toowoomba QLD.
This is a permanent full-time role paying $92,000 to $98,000 plus superannuation. You will run fortnightly
payroll for about 650 staff using Micropay, reconcile STP submissions, and look after salary packaging.
You will need at least five years of payroll experience, strong Excel skills and knowledge of the SCHADS award.
A current driver's licence and a Working with Children (Blue Card) check are essential. Hybrid work is
available after probation: three days in the office, two from home. Applications close 19 December 2026."""

JOB_SCHEMA = {
    "type": "object",
    "properties": {
        "job_title": {"type": "string"},
        "location_town": {"type": "string"},
        "state": {"type": "string", "enum": ["QLD", "NSW", "VIC", "SA", "WA", "TAS", "NT", "ACT"]},
        "employment_type": {"type": "string", "enum": ["permanent_full_time", "permanent_part_time", "contract", "casual", "temporary"]},
        "salary_min": {"type": "integer"},
        "salary_max": {"type": "integer"},
        "payroll_system": {"type": "string"},
        "min_years_experience": {"type": "integer"},
        "award_named": {"type": "string"},
        "office_days_per_week": {"type": "integer"},
        "closing_date_iso": {"type": "string"},
    },
    "required": ["job_title", "location_town", "state", "employment_type", "salary_min", "salary_max",
                 "payroll_system", "min_years_experience", "award_named", "office_days_per_week", "closing_date_iso"],
}

JOB_GOLD = {
    "job_title": "senior payroll officer", "location_town": "toowoomba", "state": "QLD",
    "employment_type": "permanent_full_time", "salary_min": 92000, "salary_max": 98000,
    "payroll_system": "micropay", "min_years_experience": 5, "award_named": "schads",
    "office_days_per_week": 3, "closing_date_iso": "2026-12-19",
}

CATEGORIES = ["ai_and_tech", "personal_finance", "travel", "health_and_fitness", "cooking", "music", "news_and_politics", "home_and_diy"]
TITLES = [
    ("How I run three local LLMs on one RTX 4090", "ai_and_tech"),
    ("Salary sacrificing into super: is it worth it in 2026?", "personal_finance"),
    ("Two weeks in Hokkaido in winter on a budget", "travel"),
    ("Fix a leaking tap washer in 10 minutes", "home_and_diy"),
    ("Zone 2 training explained for beginners over 50", "health_and_fitness"),
    ("One-pan lemon chicken with crispy potatoes", "cooking"),
    ("Why the RBA held rates again: what it means for your mortgage", "personal_finance"),
    ("Learning fingerstyle blues guitar: the turnaround", "music"),
    ("Senate inquiry hears evidence on AI copyright rules", "news_and_politics"),
    ("Driving the Nullarbor in a campervan: fuel stops and tips", "travel"),
    ("Claude vs Gemini for coding agents: a real project test", "ai_and_tech"),
    ("Re-grouting a shower without removing tiles", "home_and_diy"),
]

SUMMARY_TEXT = """The Kirra Coastal Care Committee met on Tuesday to review the dune restoration program.
Volunteers planted 4,200 native seedlings over the winter, mainly spinifex and goat's foot, which is
about 600 more than the target. Survival after twelve weeks is estimated at 78 per cent, down from
85 per cent last year, and the committee believes the drop is due to the unusually dry August.
The council has offered a grant of $18,500 for drip irrigation along the most exposed 300 metres,
but it must be accepted by 31 January 2027 and needs a matching contribution of $4,000 from the
committee. The treasurer reported a balance of $6,250, so the matching amount is affordable but
would leave little for the autumn planting. Members also raised concerns about people cutting
through the fenced areas to reach the beach; two new signs and a second access path were proposed.
The committee voted to accept the grant, to defer the second path until a cost estimate is ready,
and to ask the local surf club to help spread the message about staying on marked tracks."""

SUMMARY_FACTS = [
    (r"4,?200", "seedlings planted"),
    (r"78", "survival rate"),
    (r"18,?500", "grant amount"),
    (r"4,?000", "matching contribution"),
    (r"31 January 2027", "grant deadline"),
    (r"accept", "decision to accept grant"),
    (r"(defer|postpon|delay)", "path deferred"),
]

CODE_TASK = """Write a Python function `business_days_between(start: str, end: str) -> int`.
Both arguments are dates written in Australian long form, such as "27 June 2026".
Return the number of weekdays (Monday to Friday) from start to end, counting start but not end.
If end is on or before start, return 0. Ignore public holidays. Use only the standard library.
Return only the code in one ```python block, with no explanation."""

CODE_TESTS = """
assert business_days_between("1 December 2026", "8 December 2026") == 5
assert business_days_between("5 December 2026", "7 December 2026") == 0
assert business_days_between("4 December 2026", "7 December 2026") == 1
assert business_days_between("7 December 2026", "7 December 2026") == 0
assert business_days_between("10 December 2026", "1 December 2026") == 0
assert business_days_between("28 December 2026", "4 January 2027") == 5
assert business_days_between("1 January 2026", "1 January 2027") == 261
print("ALL_PASS")
"""

CODE_TASK_2 = """Write a Python function `free_minutes(busy: list[str]) -> int`.
Each item is a busy period in 12-hour time, such as "9:15am-11:00am" or "12:30pm-1pm" (minutes are optional,
case does not matter, spaces may appear around the dash). Periods may overlap or be in any order, and some may
start before 8am or end after 6pm. Return how many minutes between 8:00am and 6:00pm are NOT covered by any
busy period. 12pm is noon and 12am is midnight. Use only the standard library.
Return only the code in one ```python block, with no explanation."""

CODE_TESTS_2 = """
assert free_minutes([]) == 600
assert free_minutes(["9:15am-11:00am"]) == 495
assert free_minutes(["9am-10am", "9:30am - 11am", "12pm-1pm"]) == 420
assert free_minutes(["7am-9am", "5PM-7PM"]) == 480
assert free_minutes(["12:30pm-1pm", "1pm-2:15pm", "6pm-8pm"]) == 495
assert free_minutes(["6am-11pm"]) == 0
assert free_minutes(["11:59am-12:01pm"]) == 598
print("ALL_PASS")
"""

REASONING = [
    ("A recruiter places 3 candidates in week 1, and each week after that places 2 more than the week before. "
     "How many candidates are placed in total over the first 6 weeks?", 48),
    ("A care package costs $1,840 per fortnight. The government subsidy covers 72.5 per cent of it, and the family "
     "pays the rest. How many dollars does the family pay over 13 fortnights? Give a whole number.", 6578),
    ("Tegan is 3 years older than twice Kobi's age. In 4 years, the sum of their ages will be 47. How old is Kobi now?", 12),
    ("A train leaves Brisbane at 9:40 am and travels 380 km at an average of 95 km/h, with one 25-minute stop. "
     "At what time does it arrive? Answer as minutes after midnight (for example 600 for 10:00 am).", 845),
    ("A savings account starts at $10,000 and earns 4.8 per cent a year, compounded monthly. $500 is deposited at the "
     "end of every month, after that month's interest. What is the balance after 24 months, to the nearest dollar?", 23574),
    ("How many four-digit PINs have digits that strictly increase from left to right (for example 1357)?", 210),
    ("A committee of 3 is chosen from 5 recruiters and 4 admin staff. How many different committees include at least "
     "one admin staff member?", 74),
    ("An analogue clock shows 3:40. What is the smaller angle between the hour hand and the minute hand, in degrees?", 130),
]

EMAIL_TASK = """Write a short email from Greg to a client, Priya, confirming that the shortlist for her
Finance Manager role will be sent on 15 December 2026, and asking her to hold 18 December 2026 for interviews.
Rules: Australian English spelling; under 120 words; write dates as "15 December 2026" style;
do not use em dashes; sign off as Greg. Mention that the shortlist has been prioritised by experience."""


def build_long_doc() -> tuple[str, str]:
    topics = ["roster changes", "the coffee machine", "parking permits", "the end-of-year party",
              "printer toner orders", "fire warden training", "desk bookings", "the recycling bins"]
    paras = []
    for i in range(560):
        t = topics[i % len(topics)]
        paras.append(f"Note {i + 1}: The team discussed {t} again. Several people agreed the current approach "
                     f"is fine for now, and someone offered to follow up before the next meeting on item {i % 37}.")
        if i == 41:
            paras.append("Note 42b: For the record, the Kirra office first opened its doors in 1998.")
        if i == 467:
            paras.append("Note 468b: The storeroom key is now in the blue lockbox beside reception. Its code is the "
                         "year the Kirra office first opened.")
    return "\n".join(paras), "1998"


# ---------------------------------------------------------------- runner

def chat(model, system, user, *, think, fmt=None, temperature=None):
    opts = {"num_ctx": NUM_CTX}
    if temperature is not None:
        opts["temperature"] = temperature
    t0 = time.time()
    r = ollama.chat(model=model, messages=[{"role": "system", "content": system},
                                           {"role": "user", "content": user}],
                    think=think, format=fmt, options=opts, keep_alive="10m")
    wall = time.time() - t0
    m = r["message"]
    return {
        "content": m.get("content") or "",
        "thinking_chars": len(m.get("thinking") or ""),
        "eval_count": r.get("eval_count", 0),
        "gen_tps": round(r["eval_count"] / (r["eval_duration"] / 1e9), 1) if r.get("eval_duration") else None,
        "prompt_tokens": r.get("prompt_eval_count", 0),
        "prompt_tps": round(r["prompt_eval_count"] / (r["prompt_eval_duration"] / 1e9), 1) if r.get("prompt_eval_duration") else None,
        "load_s": round(r.get("load_duration", 0) / 1e9, 1),
        "wall_s": round(wall, 1),
    }


def norm(v):
    return re.sub(r"\s+", " ", str(v).strip().lower())


def t_extract(model):
    sys_ = "You extract structured facts from Australian job advertisements. Return JSON matching the schema."
    user = section(model, "Job ad", JOB_AD) + "\n\nExtract the fields. Use the ISO date format YYYY-MM-DD for closing_date_iso. Return JSON."
    r = chat(model, sys_, user, think=False, fmt=JOB_SCHEMA, temperature=0)
    try:
        got = json.loads(r["content"])
        hits = sum(1 for k, g in JOB_GOLD.items() if norm(g) in norm(got.get(k, "")))
    except Exception:
        got, hits = None, 0
    r.update(score=hits / len(JOB_GOLD), detail=got)
    return r


def t_classify(model):
    schema = {"type": "object", "properties": {"labels": {"type": "array", "items": {
        "type": "object", "properties": {"n": {"type": "integer"}, "category": {"type": "string", "enum": CATEGORIES}},
        "required": ["n", "category"]}}}, "required": ["labels"]}
    sys_ = ("You sort YouTube video titles into one category each. Categories: " + ", ".join(CATEGORIES) +
            ". Money, tax, super and interest-rate topics are personal_finance.")
    listing = "\n".join(f"{i + 1}. {t}" for i, (t, _) in enumerate(TITLES))
    user = section(model, "Titles", listing) + "\n\nGive one category for every numbered title. Return JSON."
    r = chat(model, sys_, user, think=False, fmt=schema, temperature=0)
    try:
        got = {x["n"]: x["category"] for x in json.loads(r["content"])["labels"]}
        hits = sum(1 for i, (_, g) in enumerate(TITLES) if got.get(i + 1) == g)
    except Exception:
        got, hits = None, 0
    r.update(score=hits / len(TITLES), detail=got)
    return r


def t_summarise(model):
    sys_ = "You write plain, accurate meeting summaries in Australian English for busy volunteers."
    user = section(model, "Minutes", SUMMARY_TEXT) + ("\n\nSummarise these minutes in at most 5 bullet points and under "
                                                      "110 words. Keep every number and date exact.")
    r = chat(model, sys_, user, think=False)
    txt = r["content"]
    facts = sum(1 for pat, _ in SUMMARY_FACTS if re.search(pat, txt, re.I))
    words = len(txt.split())
    score = facts / len(SUMMARY_FACTS) * (1.0 if words <= 110 else 0.8)
    r.update(score=round(score, 3), detail={"facts": facts, "words": words, "text": txt})
    return r


def t_code(model, task=CODE_TASK, tests=CODE_TESTS):
    sys_ = "You are a careful Python developer. You write correct, standard-library-only code."
    r = chat(model, sys_, task, think=True)
    m = re.search(r"```(?:python)?\n(.*?)```", r["content"], re.S)
    code = m.group(1) if m else r["content"]
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.py"
        p.write_text(code + "\n" + tests, encoding="utf-8")
        try:
            out = subprocess.run([sys.executable, "-I", str(p)], capture_output=True, text=True, timeout=30,
                                 cwd=d, creationflags=NO_WINDOW)
            ok = "ALL_PASS" in out.stdout
            err = out.stderr[-400:]
        except subprocess.TimeoutExpired:
            ok, err = False, "timeout"
    r.update(score=1.0 if ok else 0.0, detail={"error": err, "code": code})
    return r


def t_reason(model):
    schema = {"type": "object", "properties": {"answer": {"type": "number"}}, "required": ["answer"]}
    runs, hits = [], 0
    for q, gold in REASONING:
        r = chat(model, "You solve word problems carefully. Work it out, then give only the final number as JSON.",
                 section(model, "Problem", q) + "\n\nReturn JSON with the final numeric answer.", think=True, fmt=schema)
        try:
            ans = json.loads(r["content"])["answer"]
            ok = abs(float(ans) - gold) < 0.51
        except Exception:
            ans, ok = None, False
        hits += ok
        r.update(answer=ans, gold=gold, ok=ok)
        runs.append(r)
    agg = {k: round(sum(x[k] or 0 for x in runs) / len(runs), 1) for k in ("gen_tps", "prompt_tps", "wall_s")}
    agg.update(eval_count=sum(x["eval_count"] for x in runs), thinking_chars=sum(x["thinking_chars"] for x in runs),
               load_s=runs[0]["load_s"], prompt_tokens=runs[0]["prompt_tokens"], content="",
               score=hits / len(REASONING), detail=[{k: x[k] for k in ("answer", "gold", "ok", "eval_count")} for x in runs])
    return agg


def t_longctx(model):
    doc, gold = build_long_doc()
    sys_ = "You answer questions using only the document provided."
    user = section(model, "Document", doc) + "\n\nWhat is the code for the blue lockbox? Answer with the code only."
    r = chat(model, sys_, user, think=False, temperature=0)
    r.update(score=1.0 if gold in r["content"] else 0.0, detail=r["content"][:200])
    return r


def t_email(model):
    sys_ = "You write short, warm, professional emails for an Australian recruiter."
    r = chat(model, sys_, EMAIL_TASK, think=False)
    txt = r["content"]
    checks = {
        "under_120_words": len(txt.split()) < 120,
        "no_em_dash": "—" not in txt,
        "date_15": "15 December 2026" in txt,
        "date_18": "18 December 2026" in txt,
        "aus_spelling": "prioritised" in txt.lower() and "prioritized" not in txt.lower(),
        "signed_greg": bool(re.search(r"Greg\s*$", txt.strip())) or "\nGreg" in txt,
        "no_us_date": not re.search(r"\b(December \d{1,2}, 2026|\d{1,2}/\d{1,2}/20\d\d)\b", txt),
    }
    r.update(score=sum(checks.values()) / len(checks), detail={"checks": checks, "text": txt})
    return r


TASKS = [("extract_json", t_extract), ("classify", t_classify), ("summarise", t_summarise),
         ("code", t_code), ("code_hard", lambda m: t_code(m, CODE_TASK_2, CODE_TESTS_2)),("reasoning", t_reason), ("long_context_16k", t_longctx), ("email_writing", t_email)]


def unload_all():
    for m in ollama.ps().get("models", []):
        ollama.generate(model=m["model"], prompt="", keep_alive=0)
    time.sleep(3)


def run_model(model):
    unload_all()
    base_vram = vram_used_mib()
    t0 = time.time()
    ollama.generate(model=model, prompt="hi", keep_alive="10m", options={"num_ctx": NUM_CTX})
    cold_load = round(time.time() - t0, 1)
    ps = next((m for m in ollama.ps()["models"] if m["model"] == model or m["name"] == model), {})
    mem = {"cold_load_s": cold_load, "size_gb": round(ps.get("size", 0) / 1e9, 1),
           "size_vram_gb": round(ps.get("size_vram", 0) / 1e9, 1),
           "gpu_share_pct": round(100 * ps.get("size_vram", 0) / ps["size"]) if ps.get("size") else None,
           "vram_delta_mib": vram_used_mib() - base_vram}
    results = {}
    for name, fn in TASKS:
        if in_blackout():
            sys.exit("Stopped: midnight booking blackout (11:29 pm to 12:10 am Brisbane).")
        print(f"  {model} :: {name} ...", flush=True)
        try:
            results[name] = fn(model)
        except Exception as e:  # keep going so one failure does not hide the rest
            results[name] = {"score": 0.0, "error": repr(e)[:300]}
    unload_all()
    return {"model": model, "num_ctx": NUM_CTX, "memory": mem, "tasks": results,
            "ollama_version": ollama._client.get("/api/version").json().get("version"),
            "run_at": datetime.now(BNE).isoformat(timespec="minutes")}


def main(models):
    if in_blackout():
        sys.exit("Midnight booking blackout: try after 12:10 am Brisbane.")
    RESULTS.mkdir(exist_ok=True)
    day = datetime.now(BNE).strftime("%Y-%m-%d")
    allres = []
    for model in models:
        res = run_model(model)
        (RESULTS / f"{day}-{model.replace(':', '_')}.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
        allres.append(res)
    print("\nmodel | " + " | ".join(n for n, _ in TASKS) + " | avg | gen tok/s (summary) | GPU share")
    for res in allres:
        sc = [res["tasks"][n].get("score", 0) for n, _ in TASKS]
        print(f"{res['model']} | " + " | ".join(f"{s:.2f}" for s in sc) +
              f" | {sum(sc) / len(sc):.2f} | {res['tasks']['summarise'].get('gen_tps')} | {res['memory']['gpu_share_pct']}%")


if __name__ == "__main__":
    main(sys.argv[1:] or ["gemma4:12b"])
