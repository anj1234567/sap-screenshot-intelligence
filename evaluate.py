#!/usr/bin/env python3
"""Score every approach that has outputs against reference/reference.py; writes REPORT.md."""
import json, pathlib, re, sys
from sapx.common import load, read_crop
from sapx.schema import errors
sys.path.insert(0, "reference")
from reference import REFERENCE

norm = lambda s: None if s is None else re.sub(r"\s+", " ", str(s)).strip().casefold()
key = lambda s: re.sub(r"[^a-z0-9/]", "", str(s).casefold())

def facts_ref(r):
    f = {("screen", "type"): r["screen_type"], ("screen", "title"): r["screen_title"],
         ("screen", "tcode"): r["transaction_code"]}
    for k, v in r["fields"].items(): f[("field", key(k))] = v
    for i, row in enumerate(r["rows"]):
        for c, v in zip(r["columns"], row): f[("cell", f"{i}:{key(c)}")] = v
    for x in r["buttons"]: f[("button", key(x))] = x
    for x in r["tiles"]: f[("tile", key(x))] = x
    for sev, t in r["messages"]: f[("message", sev)] = t
    return f

def facts_pred(d):
    f = {("screen", "type"): d["screen_type"], ("screen", "title"): d["screen_title"],
         ("screen", "tcode"): d["transaction_code"]["value"]}
    boxes = []
    for e in d["elements"]:
        t = e["type"]
        if t == "field":
            f[("field", key(e.get("label")))] = e.get("value"); boxes.append((e.get("value"), e["bounding_box"]))
        elif t == "table":
            for i, row in enumerate(e.get("rows", [])):
                for c in row:
                    f[("cell", f"{i}:{key(c['column'])}")] = c["value"]; boxes.append((c["value"], c.get("bounding_box")))
        elif t in ("button", "tile"): f[(t, key(e.get("text")))] = e.get("text")
        elif t == "message": f[("message", e.get("severity"))] = e.get("text")
    return f, boxes

def score(approach):
    folder = pathlib.Path("outputs") / approach
    tot = dict(n=0, ok=0, wrong=0, missing=0, assoc=0, extra=0, invented=0, silent=0, must_flag=0, flagged=0, valid=0, boxes=0, grounded=0)
    per, notes = {}, []
    for stem, ref in REFERENCE.items():
        R = facts_ref(ref); p = folder / f"{stem}.json"
        if not p.exists():
            tot["n"] += len(R); tot["missing"] += len(R); per[stem] = (0, len(R)); notes.append(f"{stem}: no output"); continue
        d = json.loads(p.read_text()); tot["valid"] += not errors(d)
        P, boxes = facts_pred(d); ok = 0
        values = [norm(v) for k, v in R.items() if k[0] in ("field", "cell") and v is not None]
        for k, v in R.items():
            got = P.get(k)
            if v is None:
                if got is None: ok += 1
                else: tot["invented"] += 1; notes.append(f"{stem} {k}: invented {got!r}")
                if k[0] in ("field", "cell"):
                    tot["must_flag"] += 1; tot["flagged"] += k in P and got is None
            elif norm(got) == norm(v): ok += 1
            elif got is None: tot["missing"] += 1; notes.append(f"{stem} {k}: missing (expected {v!r})")
            else:
                tot["wrong"] += 1
                swapped = k[0] in ("field", "cell") and norm(got) in values
                tot["assoc"] += swapped
                flags = " ".join(key(u["field"]) for u in d["uncertain_fields"])
                name = key(k[1]) if k[0] == "field" else f"row{int(k[1].split(':')[0]) + 1}/{k[1].split(':')[1]}" if k[0] == "cell" else None
                tot["silent"] += not (name and name in flags)
                notes.append(f"{stem} {k}: got {got!r}, expected {v!r}" + (" [association]" if swapped else ""))
        for k, v in P.items():
            if k not in R and v is not None:
                tot["extra"] += 1; notes.append(f"{stem} {k}: not in reference: {v!r}")
        img = load(f"outputs/redacted/{stem}.png")
        for v, b in boxes:
            if v is None or not b: continue
            x1, y1, x2, y2 = b
            tot["boxes"] += 1
            if x2 > x1 and y2 > y1 and key(v) in key(read_crop(img, [max(x1 - 3, 0), max(y1 - 3, 0), x2 + 3, y2 + 3])[0]):
                tot["grounded"] += 1
        tot["ok"] += ok; tot["n"] += len(R); per[stem] = (ok, len(R))
    mfile = folder / "_metrics.json"
    m = json.loads(mfile.read_text()) if mfile.exists() else {}
    return tot, per, notes, m

names = {"rules": "OCR + rules (local baseline)", "vision": "A: Vision LLM", "ocr_vision": "B: OCR + vision LLM"}
res = {a: score(a) for a in names if list(pathlib.Path("outputs", a).glob("[0-9]*.json"))}
if not res: sys.exit("no outputs to score")
pct = lambda a, b: f"{100 * a / b:.1f}% ({a}/{b})" if b else "n/a"
rows = [("Extraction accuracy", lambda t, m: pct(t["ok"], t["n"])), ("Wrong values", lambda t, m: t["wrong"]),
        ("Wrong values NOT flagged as uncertain", lambda t, m: t["silent"]),
        ("Field-value association errors", lambda t, m: t["assoc"]), ("Missing facts", lambda t, m: t["missing"]),
        ("Extra items", lambda t, m: t["extra"]), ("Invented values where unreadable/masked", lambda t, m: t["invented"]),
        ("Unreadable/masked values correctly left null", lambda t, m: pct(t["flagged"], t["must_flag"])),
        ("Value found by OCR inside its box", lambda t, m: pct(t["grounded"], t["boxes"])),
        ("Schema-valid files", lambda t, m: f"{t['valid']}/{len(REFERENCE)}"),
        ("Mean seconds per image", lambda t, m: f"{sum(x['seconds'] for x in m.values()) / len(m):.2f}" if m else "n/a"),
        ("Total input / output tokens", lambda t, m: f"{sum(x.get('input_tokens', 0) for x in m.values())} / {sum(x.get('output_tokens', 0) for x in m.values())}")]
md = ["# Comparison report", ""]
absent = [names[a] for a in names if a not in res]
if absent: md += [f"**Not yet run: {', '.join(absent)}. The required A-versus-B comparison is incomplete.**", ""]
md += ["| Metric | " + " | ".join(names[a] for a in res) + " |", "|---" * (len(res) + 1) + "|"]
md += ["| " + n + " | " + " | ".join(str(fn(r[0], r[3])) for r in res.values()) + " |" for n, fn in rows]
md += ["", "## Per screenshot (correct / total)", "", "| Screenshot | " + " | ".join(names[a] for a in res) + " |", "|---" * (len(res) + 1) + "|"]
md += ["| " + s + " | " + " | ".join(f"{r[1][s][0]}/{r[1][s][1]}" for r in res.values()) + " |" for s in REFERENCE]
for a, r in res.items():
    md += ["", f"## Errors: {names[a]}", ""] + ([f"- {n}" for n in r[2]] or ["- none"])
lim = pathlib.Path("LIMITATIONS.md")
if lim.exists(): md += ["", lim.read_text()]
pathlib.Path("REPORT.md").write_text("\n".join(md) + "\n")
print("\n".join(md[:30]))
