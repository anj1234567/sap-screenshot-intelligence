## Submission status
- Done: local redaction, OCR + rules baseline, JSON for all 15 samples, report, demo GIF.
- Not run: vision LLM and OCR + vision LLM (code included, tested with a mock model only), so their comparison is missing.
- The 81% score is for the baseline only, against AI-drafted references not yet manually verified.
- Prepared with AI assistance.
  
# SAP Screenshot Intelligence (prototype)

screenshot -> local redaction (pixels blacked out) -> extraction -> schema-validated JSON -> chat context

| Approach | Flag | Needs API key |
|---|---|---|
| Local baseline: OCR + layout rules | `rules` | no |
| A: vision LLM on the image | `vision` | yes |
| B: OCR text and coordinates + vision LLM | `ocr_vision` | yes |

## Setup
Install Tesseract 5 (Ubuntu: `apt install tesseract-ocr`; Windows: UB Mannheim installer, add to PATH), then:

    pip install -r requirements.txt

## Run
    python run.py --approach rules
    export ANTHROPIC_API_KEY=...        # PowerShell: $env:ANTHROPIC_API_KEY="..."
    python run.py --approach vision
    python run.py --approach ocr_vision
    python evaluate.py                  # writes REPORT.md
    python demo.py ocr_vision           # writes outputs/demo.gif
    python context.py outputs/rules/07_error_popup_missing_purch_org.json
    python -m pytest -q tests

`SAPX_MODEL` changes the model (default `claude-sonnet-5-6`). API calls are billed. To use another provider, change the client call in `sapx/vlm.py`.

## Output conventions
Boxes are [x1,y1,x2,y2] pixels. Status is observed, inferred, uncertain, redacted or not_visible.
An `uncertain` item may keep the raw OCR reading; do not treat it as fact. `inferences` is kept apart from `elements`.

## Demo (2 minutes)
1. `python run.py --approach rules`: all samples processed.
2. Open `outputs/demo.gif`.
3. Show the obscured quantities in `outputs/rules/14_*.json` under `uncertain_fields`.
4. Run `context.py` on sample 07 to show the hand-off to the assistant.
5. `pytest`: seeded names and emails are destroyed before any API call.
