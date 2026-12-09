#!/usr/bin/env python3
"""
Analyze a client's workout log (Hevy CSV export, or any CSV/XLSX with similar columns).

Usage:
    python3 analyze_workouts.py <file.csv|file.xlsx> [--weeks 8] [--out report.json]

Prints a plain-text summary and writes a JSON file with every number,
so the report can be written from computed figures, not guesses.

Expected columns (Hevy export, English or German app language):
    title, start_time, exercise_title, exercise_notes, description,
    set_type, weight_kg, reps, distance_km, duration_seconds, rpe
"""
import argparse
import json
import re
import sys
from datetime import datetime, timedelta

import pandas as pd

# ---------- date parsing (Hevy writes dates in the app language) ----------
MONTHS = {
    # German
    "jan": 1, "feb": 2, "märz": 3, "marz": 3, "mär": 3, "apr": 4, "mai": 5,
    "juni": 6, "jun": 6, "juli": 7, "jul": 7, "aug": 8, "sept": 9, "sep": 9,
    "okt": 10, "nov": 11, "dez": 12,
    # English
    "mar": 3, "may": 5, "oct": 10, "dec": 12, "january": 1, "february": 2,
    "march": 3, "april": 4, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12,
}


def parse_date(s):
    if pd.isna(s):
        return pd.NaT
    s = str(s).strip()
    try:
        return pd.to_datetime(s, format="ISO8601")
    except Exception:
        pass
    m = re.match(r"(\d{1,2})\s+([A-Za-zäÄ]+)\.?\s+(\d{4}),?\s+(\d{1,2}):(\d{2})", s)
    if m:
        d, mon, y, hh, mm = m.groups()
        mon_n = MONTHS.get(mon.lower().rstrip("."))
        if mon_n:
            return datetime(int(y), mon_n, int(d), int(hh), int(mm))
    m = re.match(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4}),?\s+(\d{1,2}):(\d{2})", s)
    if m:
        mon, d, y, hh, mm = m.groups()
        mon_n = MONTHS.get(mon.lower()[:4]) or MONTHS.get(mon.lower()[:3])
        if mon_n:
            return datetime(int(y), mon_n, int(d), int(hh), int(mm))
    try:
        return pd.to_datetime(s, dayfirst=True)
    except Exception:
        return pd.NaT


# ---------- exercise grouping ----------
# keyword -> group. Checked in order; first match wins. Lowercase.
GROUPS = [
    ("neck", ["neck", "nacken"]),
    ("hinge", ["kreuzheben", "deadlift", "good morning", "rdl", "rumänisch",
               "romanian", "hyperextension", "hip thrust", "glute", "beckenheben",
               "pull through", "swing", "jefferson", "nordic", "ham raise",
               "beinbeugen", "leg curl"]),
    ("squat / single leg", ["squat", "kniebeuge", "lunge", "ausfallschritt",
                            "split", "bulgar", "pistol", "step", "beinstrecken",
                            "leg extension", "beinpresse", "leg press", "wall sit",
                            "lateraler"]),
    ("horizontal push", ["bankdrücken", "bench", "floor press", "brustpresse",
                         "chest press", "liegestütz", "push up", "push-up",
                         "dips", "dip", "butterfly", "fliegende (maschine)",
                         "crossover", "fly"]),
    ("vertical push", ["schulterdrücken", "shoulder press", "schulterpresse",
                       "overhead", "landmine press", "landminen-press"]),
    ("vertical pull", ["klimmzug", "chin up", "pull up", "pull-up", "latzug",
                       "latziehen", "lat pull", "scapular"]),
    ("horizontal pull", ["rudern", "row", "face pull", "reverse fliegende",
                         "fliegende reverse", "reverse fly", "rear delt"]),
    ("arms / shoulders small", ["curl", "trizeps", "triceps", "stirndrücken",
                                "skull", "seitheben", "lateral raise", "frontheben",
                                "front raise", "y-raise", "external rotation",
                                "schulterheben", "shrug", "wrist"]),
    ("core / carry", ["plank", "crunch", "bauchpresse", "twist", "pallof",
                      "knieheben", "beinheben", "leg raise", "halo", "body saw",
                      "side bend", "carry", "walk", "bird dog", "dead bug",
                      "cable core", "mountain climber", "copen"]),
    ("calves", ["wadenheben", "calf"]),
    ("cardio / conditioning", ["bike", "fahrrad", "spinning", "laufband",
                               "treadmill", "crosstrainer", "elliptical",
                               "ruder", "rowing", "seilspringen", "jump rope",
                               "treppen", "stair", "jumping jack", "dance"]),
    ("power / plyo", ["jump", "clean", "slam", "klatschen", "clap"]),
    ("mobility", ["dehnen", "stretch", "mobility"]),
]

PUSH = {"horizontal push", "vertical push"}
MAIN_GROUPS = {"hinge", "squat / single leg", "horizontal push", "vertical push",
               "horizontal pull", "vertical pull"}
# Exercises where weight_kg is load added to bodyweight (or assistance)
ADDED_LOAD_WORDS = ["gewichtet", "weighted", "unterstützt", "assisted", "dip",
                    "klimmzug", "chin up", "pull up", "sissy"]
PULL = {"horizontal pull", "vertical pull"}

# Main lifts worth a 1RM estimate, matched by keyword on the exercise title.
# Barbell/machine lifts give the most reliable estimates.
INJURY_WORDS = ["injur", "verletz", "pain", "schmerz", "hurt", "rehab", "physio",
                "phyio", "doctor", "arzt", "perscrib", "prescrib", "tweak",
                "strain", "sprain", "sore", "workaround", "work around",
                "adjust", "adust", "knee", "knie", "neck", "nexk", "nacken",
                "back", "rücken", "shoulder", "schulter", "hip", "hüfte",
                "sleep", "tired", "müde", "fatigue"]


def group_for(name):
    n = name.lower()
    for g, keys in GROUPS:
        if any(k in n for k in keys):
            return g
    return "other"


def round_to(x, step=2.5):
    return round(x / step) * step


def e1rm(weight, reps):
    """Average of Epley and Brzycki. Only trusted for 1-10 reps."""
    if weight is None or reps is None or reps < 1 or reps > 10 or weight <= 0:
        return None
    if reps == 1:
        return float(weight)
    epley = weight * (1 + reps / 30)
    brzycki = weight * 36 / (37 - reps)
    return (epley + brzycki) / 2


def load_table(path):
    if path.lower().endswith((".xlsx", ".xls")):
        df = pd.read_excel(path)
    else:
        df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]
    # light column aliasing for non-Hevy sheets
    alias = {"exercise": "exercise_title", "date": "start_time",
             "weight": "weight_kg", "kg": "weight_kg", "workout": "title",
             "notes": "exercise_notes", "type": "set_type"}
    for a, b in alias.items():
        if a in df.columns and b not in df.columns:
            df = df.rename(columns={a: b})
    for col in ["title", "description", "exercise_notes", "set_type",
                "weight_kg", "reps", "distance_km", "duration_seconds", "rpe"]:
        if col not in df.columns:
            df[col] = pd.NA
    df["date"] = df["start_time"].map(parse_date)
    df["exercise_title"] = df["exercise_title"].astype(str).str.strip()
    # merge names that differ only by capital letters or spaces
    canon = {}
    for name in df["exercise_title"].unique():
        k = re.sub(r"\s+", " ", name.lower())
        canon.setdefault(k, name)
    df["exercise_title"] = df["exercise_title"].map(
        lambda n: canon[re.sub(r"\s+", " ", n.lower())])
    for col in ["weight_kg", "reps", "distance_km", "duration_seconds", "rpe"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["set_type"] = df["set_type"].fillna("normal").astype(str).str.lower()
    df["group"] = df["exercise_title"].map(group_for)
    df["session"] = df["title"].astype(str) + " | " + df["start_time"].astype(str)
    return df


def flag_data_issues(df):
    """Find sets that look like typos so the coach can confirm them."""
    issues = []
    work = df[df["set_type"] != "warmup"]
    for (sess, ex), g in work.groupby(["session", "exercise_title"]):
        for col, label in [("reps", "reps"), ("weight_kg", "weight")]:
            vals = g[col].dropna()
            vals = vals[vals > 0]  # 0 kg = bodyweight or band, not a typo signal
            if len(vals) < 2:
                continue
            for idx, v in vals.items():
                others = vals.drop(idx)
                med = others.median()
                if med and med > 0 and v > 0 and (v / med >= 3 or med / v >= 3):
                    issues.append({
                        "date": str(g.loc[idx, "date"].date()) if pd.notna(g.loc[idx, "date"]) else "",
                        "exercise": ex, "field": label, "value": float(v),
                        "rest_of_session_typical": float(med),
                        "why": f"{label} is far off the other sets in this session",
                    })
    long_dur = df[df["duration_seconds"] > 3 * 3600]
    for _, r in long_dur.iterrows():
        issues.append({"date": str(r["date"].date()) if pd.notna(r["date"]) else "",
                       "exercise": r["exercise_title"], "field": "duration",
                       "value": float(r["duration_seconds"]),
                       "why": "longer than 3 hours, probably a timer left running"})
    zero_dur = df[(df["duration_seconds"] == 0)]
    for _, r in zero_dur.iterrows():
        issues.append({"date": str(r["date"].date()) if pd.notna(r["date"]) else "",
                       "exercise": r["exercise_title"], "field": "duration",
                       "value": 0.0, "why": "0 seconds logged, set was probably not timed"})
    return issues


def clean(df, issues):
    """Drop flagged outlier values from calculations (they stay listed in issues)."""
    d = df.copy()
    bad = {(i["date"], i["exercise"], i["field"], i["value"]) for i in issues}
    def is_bad(r, field, col):
        dt = str(r["date"].date()) if pd.notna(r["date"]) else ""
        v = r[col]
        return pd.notna(v) and (dt, r["exercise_title"], field, float(v)) in bad
    mask = d.apply(lambda r: is_bad(r, "reps", "reps") or is_bad(r, "weight", "weight_kg"), axis=1)
    d.loc[mask, ["weight_kg", "reps"]] = pd.NA
    d.loc[d["duration_seconds"] > 3 * 3600, "duration_seconds"] = pd.NA
    return d


def analyze(path, weeks):
    df = load_table(path)
    if df["date"].isna().all():
        sys.exit("Could not read any dates. Check the start_time column.")
    issues = flag_data_issues(df)
    d = clean(df, issues)

    end = d["date"].max()
    start = d["date"].min()
    recent_cut = end - timedelta(weeks=weeks)
    prev_cut = recent_cut - timedelta(weeks=weeks)

    sessions = d.groupby("session").agg(date=("date", "first"),
                                        title=("title", "first")).sort_values("date")
    sessions["day"] = sessions["date"].dt.normalize()
    days = sessions["day"].drop_duplicates().sort_values()

    # ---- consistency ----
    def per_week(a, b):
        n = days[(days > a) & (days <= b)].shape[0]
        return round(n / weeks, 1)

    gaps = []
    prev = None
    for dday in days:
        if prev is not None and (dday - prev).days >= 14:
            gaps.append({"from": str(prev.date()), "to": str(dday.date()),
                         "days": int((dday - prev).days)})
        prev = dday

    weekly = (days.dt.to_period("W").value_counts().sort_index())
    consistency = {
        "first_session": str(start.date()), "last_session": str(end.date()),
        "training_days_total": int(days.shape[0]),
        "sessions_per_week_recent": per_week(recent_cut, end),
        "sessions_per_week_previous": per_week(prev_cut, recent_cut),
        "breaks_of_2_weeks_or_more": gaps,
        "weeks_with_0_sessions_in_last_12": int(
            12 - weekly[weekly.index >= (end - timedelta(weeks=12)).to_period("W")].shape[0]),
    }

    # ---- volume by movement group (normal sets only) ----
    work = d[d["set_type"] != "warmup"].copy()
    work["sets"] = 1
    work["tonnage"] = (work["weight_kg"].fillna(0) * work["reps"].fillna(0))
    r = work[work["date"] > recent_cut]
    p = work[(work["date"] > prev_cut) & (work["date"] <= recent_cut)]
    vol = []
    for g in sorted(work["group"].unique()):
        vol.append({
            "group": g,
            "sets_per_week_recent": round(r[r["group"] == g]["sets"].sum() / weeks, 1),
            "sets_per_week_previous": round(p[p["group"] == g]["sets"].sum() / weeks, 1),
        })
    push_r = r[r["group"].isin(PUSH)]["sets"].sum()
    pull_r = r[r["group"].isin(PULL)]["sets"].sum()
    balance = {
        "push_sets_recent": int(push_r), "pull_sets_recent": int(pull_r),
        "pull_to_push_ratio": round(pull_r / push_r, 2) if push_r else None,
    }

    # ---- per exercise progress ----
    exercises = []
    for ex, g in work.groupby("exercise_title"):
        g = g.sort_values("date")
        n_sessions = g["session"].nunique()
        entry = {"exercise": ex, "group": g["group"].iloc[0],
                 "sessions_logged": int(n_sessions),
                 "last_done": str(g["date"].max().date())}
        loaded = g.dropna(subset=["weight_kg", "reps"])
        loaded = loaded[loaded["weight_kg"] > 0]
        added_load = any(k in ex.lower() for k in ADDED_LOAD_WORDS)
        if added_load and not loaded.empty:
            best_set = loaded.sort_values(["weight_kg", "reps"]).iloc[-1]
            entry["heaviest_set"] = f'+{best_set["weight_kg"]:g} kg x {int(best_set["reps"])}'
            entry["heaviest_set_date"] = str(best_set["date"].date())
            entry["e1rm_note"] = ("weight is added to bodyweight; need the client's "
                                  "bodyweight before a 1RM means anything")
            loaded = loaded.iloc[0:0]
        elif not loaded.empty:
            loaded = loaded.assign(e1rm=[e1rm(w, int(rp)) for w, rp in
                                         zip(loaded["weight_kg"], loaded["reps"])])
            est = loaded.dropna(subset=["e1rm"])
            best_set = loaded.sort_values(["weight_kg", "reps"]).iloc[-1]
            entry["heaviest_set"] = f'{best_set["weight_kg"]:g} kg x {int(best_set["reps"])}'
            entry["heaviest_set_date"] = str(best_set["date"].date())
            if not est.empty:
                er = est[est["date"] > recent_cut]["e1rm"]
                ep = est[(est["date"] > prev_cut) & (est["date"] <= recent_cut)]["e1rm"]
                entry["e1rm_best_all_time"] = round(est["e1rm"].max(), 1)
                entry["e1rm_best_all_time_date"] = str(
                    est.loc[est["e1rm"].idxmax(), "date"].date())
                entry["e1rm_best_recent"] = round(er.max(), 1) if not er.empty else None
                entry["e1rm_best_previous"] = round(ep.max(), 1) if not ep.empty else None
                if entry["e1rm_best_recent"] and entry["e1rm_best_previous"]:
                    ch = (entry["e1rm_best_recent"] / entry["e1rm_best_previous"] - 1) * 100
                    entry["e1rm_change_pct"] = round(ch, 1)
                base = entry["e1rm_best_recent"] or entry["e1rm_best_all_time"]
                entry["load_table_from"] = "recent" if entry["e1rm_best_recent"] else "all time (no recent sets)"
                entry["percent_loads_kg"] = {
                    f"{pct}%": round_to(base * pct / 100) for pct in (60, 65, 70, 75, 80, 85, 90)}
            else:
                entry["e1rm_note"] = "no sets of 1-10 reps, so no 1RM estimate"
        else:
            bw = g.dropna(subset=["reps"])
            if not bw.empty:
                entry["best_reps_bodyweight"] = int(bw["reps"].max())
                entry["avg_reps_recent"] = round(bw[bw["date"] > recent_cut]["reps"].mean(), 1) \
                    if not bw[bw["date"] > recent_cut].empty else None
            t = g.dropna(subset=["duration_seconds"])
            if not t.empty:
                entry["best_time_s"] = int(t["duration_seconds"].max())
        exercises.append(entry)
    exercises.sort(key=lambda e: -e["sessions_logged"])

    # ---- notes, titles and descriptions that may mean injuries or context ----
    notes = []
    seen = set()
    for _, row in df.iterrows():
        for field in ["exercise_notes", "description", "title"]:
            txt = row.get(field)
            if pd.isna(txt) or not str(txt).strip():
                continue
            txt = str(txt).strip()
            key = (field, txt, row["exercise_title"] if field == "exercise_notes" else "")
            if key in seen:
                continue
            seen.add(key)
            hit = [w for w in INJURY_WORDS if w in txt.lower()]
            if field == "title" and not hit:
                continue
            notes.append({"date": str(row["date"].date()) if pd.notna(row["date"]) else "",
                          "where": field,
                          "exercise": row["exercise_title"] if field == "exercise_notes" else "",
                          "text": txt, "possible_health_flag": bool(hit)})

    rpe_logged = int(df["rpe"].notna().sum())
    data_quality = {
        "rows": int(len(df)), "sets_with_rpe": rpe_logged,
        "rpe_missing": rpe_logged == 0,
        "bodyweight_sets_without_weight": int(((df["weight_kg"].isna()) & df["reps"].notna()).sum()),
        "exercise_names_count": int(df["exercise_title"].nunique()),
        "possible_typos": issues,
    }

    return {"source_file": path, "window_weeks": weeks,
            "recent_window": f"{recent_cut.date()} to {end.date()}",
            "previous_window": f"{prev_cut.date()} to {recent_cut.date()}",
            "consistency": consistency, "volume_by_group": vol,
            "push_pull_balance": balance, "exercises": exercises,
            "notes_and_flags": notes, "data_quality": data_quality}


def print_summary(res):
    c = res["consistency"]
    print(f"Data: {c['first_session']} to {c['last_session']}, "
          f"{c['training_days_total']} training days")
    print(f"Recent window: {res['recent_window']} | previous: {res['previous_window']}")
    print(f"Sessions/week recent {c['sessions_per_week_recent']} vs previous "
          f"{c['sessions_per_week_previous']}")
    if c["breaks_of_2_weeks_or_more"]:
        print("Breaks of 2+ weeks:", ", ".join(
            f"{g['from']}→{g['to']} ({g['days']}d)" for g in c["breaks_of_2_weeks_or_more"]))
    b = res["push_pull_balance"]
    print(f"Push sets {b['push_sets_recent']} vs pull sets {b['pull_sets_recent']} "
          f"(pull:push {b['pull_to_push_ratio']})")
    print("\nSets per week by group (recent vs previous):")
    for v in res["volume_by_group"]:
        print(f"  {v['group']:<26} {v['sets_per_week_recent']:>5} vs {v['sets_per_week_previous']}")
    print("\nMain lifts with 1RM estimates (3+ sessions):")
    for e in res["exercises"]:
        if (e.get("e1rm_best_all_time") and e["sessions_logged"] >= 3
                and e["group"] in MAIN_GROUPS):
            ch = e.get("e1rm_change_pct")
            print(f"  {e['exercise'][:42]:<42} best {e['heaviest_set']:<14} "
                  f"e1RM recent {e.get('e1rm_best_recent')} prev {e.get('e1rm_best_previous')}"
                  f"{'' if ch is None else f' ({ch:+}%)'}")
    print("\nPossible health or context notes:")
    for n in res["notes_and_flags"]:
        if n["possible_health_flag"]:
            print(f"  {n['date']} [{n['where']}] {n['exercise']} {n['text']}")
    q = res["data_quality"]
    print(f"\nData quality: RPE logged on {q['sets_with_rpe']} sets; "
          f"{len(q['possible_typos'])} possible typos")
    for t in q["possible_typos"]:
        print(f"  {t['date']} {t['exercise']}: {t['field']} {t['value']:g} ({t['why']})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--weeks", type=int, default=8)
    ap.add_argument("--out", default="analysis.json")
    a = ap.parse_args()
    res = analyze(a.file, a.weeks)
    with open(a.out, "w") as f:
        json.dump(res, f, indent=2, ensure_ascii=False, default=str)
    print_summary(res)
    print(f"\nFull numbers saved to {a.out}")
