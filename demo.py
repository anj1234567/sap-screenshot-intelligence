#!/usr/bin/env python3
"""Builds outputs/demo.gif: original -> redacted -> detected elements. Run after run.py."""
import json, pathlib, sys
from PIL import Image, ImageDraw
approach = sys.argv[1] if len(sys.argv) > 1 else "rules"
frames = []
for stem in ["02_me21n_purchase_order", "03_me51n_purchase_requisition", "07_error_popup_missing_purch_org",
             "14_obscured_content_uncertainty"]:
    d = json.loads(pathlib.Path(f"outputs/{approach}/{stem}.json").read_text())
    for label, src in (("1. original", f"samples/{stem}.png"), ("2. redacted locally", f"outputs/redacted/{stem}.png"),
                       (f"3. extracted ({approach}); red = not observed", f"outputs/redacted/{stem}.png")):
        im = Image.open(src).convert("RGB"); g = ImageDraw.Draw(im)
        if label.startswith("3"):
            for e in d["elements"]:
                items = [c for r in e["rows"] for c in r] if e["type"] == "table" else [e]
                for c in items:
                    if c.get("bounding_box"):
                        g.rectangle(c["bounding_box"], outline=(0, 150, 60) if c.get("status") == "observed" else (210, 0, 0), width=3)
        g.rectangle([0, 850, 1440, 900], fill=(0, 0, 0)); g.text((20, 862), f"{stem}  |  {label}", fill="white", font_size=24)
        frames.append(im.resize((960, 600)))
frames[0].save("outputs/demo.gif", save_all=True, append_images=frames[1:], duration=1800, loop=0)
