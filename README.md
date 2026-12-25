# SAP Screenshot Intelligence (prototype)

Turns SAP GUI and Fiori screenshots into structured, schema-validated JSON that an AI-AMS chat assistant can use for incident analysis.

## Pipeline

screenshot → local masking of sensitive data → extraction → JSON schema validation → chat context

## Features

- Extracts screen titles, transaction codes, fields and values, tables, buttons, tiles and messages, with bounding boxes.
- Marks each value as observed, uncertain, redacted or not visible, and keeps inferences separate from on-screen facts.
- Blacks out detected sensitive pixels before any API call.
- Evaluates outputs against reference data and reports association errors.

## Extraction approaches

| Approach | Flag | API key |
|---|---|---|
| Local baseline: OCR + layout rules | `rules` | Not needed |
| Vision LLM on the image | `vision` | Required |
| OCR text and coordinates + vision LLM | `ocr_vision` | Required |

## Baseline results (15 sample screenshots)

| Measure | Result |
|---|---|
| Schema-valid JSON files | 15/15 |
| Extraction accuracy | 81.0% (281/347) |
| Field-value association errors | 0 |
| Unreadable or masked values left empty | 10/10 |
| Wrong values not flagged as uncertain | 2 |

These figures are for the local OCR + rules baseline. See `REPORT.md` for per-screenshot results.

## Project structure

| Path | Contents |
|---|---|
| `sapx/` | Redaction, OCR, rules, LLM calls, schema |
| `samples/` | Input screenshots |
| `outputs/` | JSON outputs, masked images, demo GIF |
| `reference/` | Reference data for scoring |
| `tests/` | Privacy and LLM-path tests (mock model) |

## Setup

Install Tesseract 5 and add it to PATH, then:

    pip install -r requirements.txt

## Run

    python run.py --approach rules
    python run.py --approach vision        # needs ANTHROPIC_API_KEY
    python run.py --approach ocr_vision    # needs ANTHROPIC_API_KEY
    python evaluate.py
    python demo.py rules
    python context.py outputs/rules/07_error_popup_missing_purch_org.json
    python -m pytest -q tests

`SAPX_MODEL` sets the model (default `claude-sonnet-5-6`).

## Output conventions

Boxes are `[x1, y1, x2, y2]` in pixels. An uncertain item may keep the raw OCR reading, so it should be confirmed before use.

## Demo

![Original, masked and extracted views](outputs/demo.gif)

## Limitations

- Rules were tuned on these synthetic samples, so accuracy on real SAP screens is likely to differ.
- OCR can confuse 0/O and 1/l, and can miss short table cells or misread headers.
- Redaction is pattern and label based and is not a complete data-loss-prevention control.
- Vendor IDs, document numbers and amounts are not masked by default.
