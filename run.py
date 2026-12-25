#!/usr/bin/env python3
"""python run.py --approach rules|vision|ocr_vision [--input samples] [--strict-redaction]"""
import argparse, json, pathlib, time, sys
import cv2
from sapx import rules, vlm
from sapx.common import load
from sapx.redact import redact
from sapx.schema import errors

ap = argparse.ArgumentParser()
ap.add_argument("--approach", choices=["rules", "vision", "ocr_vision"], required=True)
ap.add_argument("--input", default="samples")
ap.add_argument("--strict-redaction", action="store_true")
a = ap.parse_args()
out = pathlib.Path("outputs") / a.approach
red_dir = pathlib.Path("outputs/redacted")
out.mkdir(parents=True, exist_ok=True); red_dir.mkdir(parents=True, exist_ok=True)
metrics, failed = {}, []
files = sorted(p for p in pathlib.Path(a.input).iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
for f in files:
    try:
        safe, log = redact(load(f), a.strict_redaction)     # always before any API call
        cv2.imwrite(str(red_dir / f"{f.stem}.png"), safe)
        if a.approach == "rules":
            t0 = time.time(); doc = rules.extract(safe); m = {"seconds": round(time.time() - t0, 2)}
        else:
            doc, m = vlm.extract(safe, use_ocr=a.approach == "ocr_vision")
        doc["source_image"] = f.name
        doc["privacy"] = {"redactions": log}
        problems = errors(doc)
        if problems: raise ValueError(problems[:3])
        (out / f"{f.stem}.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False))
        metrics[f.stem] = m
        print(f"ok   {f.name}  {m['seconds']}s  uncertain={len(doc['uncertain_fields'])}")
    except Exception as e:
        failed.append(f.name); print(f"FAIL {f.name}: {type(e).__name__}: {e}")
(out / "_metrics.json").write_text(json.dumps(metrics, indent=1))
print(f"{len(files) - len(failed)}/{len(files)} processed")
sys.exit(1 if failed else 0)
