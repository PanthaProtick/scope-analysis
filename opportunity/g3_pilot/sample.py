"""Draw the 15 G3 pilot papers from data/papers.csv. Standard library only.
Run from the repository root: python opportunity/g3_pilot/sample.py
Rules and seed were fixed before the draw. Writes frame.csv (every candidate, with draw order)."""
import csv, random, re
csv.field_size_limit(10**9)
SEED = 20261227
QUOTA = {"miccai": 8, "astar": 7}   # proportional to the 61 eligible papers
EXCLUDE = {  # title prefix: reason (decided from the abstract)
    "ORBIT": "eye disease, not cancer slides",
    "Clinical-Injection Transformer": "kidney disease, not cancer survival",
    "Case-Specific Priors": "scored by AUC, not C-index",
    "Deep-IMMA": "scored by AUROC on tissue cores",
    "A flexible deep learning framework": "general survival method, mostly not slides",
    "Multimodal Hypergraph Guide Learning": "predicts from CT, slides only guide training",
    "Hundredfold Accelerating": "slide classification and speed, not survival comparison",
    "LLM-guided Multi-modal": "5-year outcome from CT, slides and notes",
}
rows = []
for r in csv.DictReader(open("data/papers.csv", encoding="utf-8")):
    text = r["title"] + " " + r["abstract"]
    if re.search(r"surviv|prognos", r["title"], re.I) and re.search(
            r"whole.slide|WSI|patholog|histolog|gigapixel|H&E", text, re.I):
        why = next((v for k, v in EXCLUDE.items() if r["title"].startswith(k)), "")
        rows.append(dict(group=r["group"], year=r["year"], venue=r["venue"], title=r["title"],
                         url=r["url"], code_url=r["code_url"], excluded=why, draw_order="", role=""))
rng = random.Random(SEED)
for g, q in QUOTA.items():
    pool = sorted((x for x in rows if x["group"] == g and not x["excluded"]), key=lambda x: x["title"])
    rng.shuffle(pool)
    for i, x in enumerate(pool, 1):
        x["draw_order"], x["role"] = i, "pilot" if i <= q else "reserve"
rows.sort(key=lambda x: (x["group"], x["draw_order"] or 999))
with open("opportunity/g3_pilot/frame.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(rows)
print(len(rows), "candidates;", sum(not x["excluded"] for x in rows), "eligible",
      {g: sum(x["group"] == g and not x["excluded"] for x in rows) for g in QUOTA})
for x in rows:
    if x["role"] == "pilot" or (x["draw_order"] and x["draw_order"] <= QUOTA[x["group"]] + 3):
        print(x["role"], x["group"], x["draw_order"], x["year"], x["venue"], x["title"][:90], x["url"], x["code_url"])
