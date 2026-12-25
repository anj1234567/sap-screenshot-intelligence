## Key limitations

- The baseline's rules and thresholds were written and tuned while looking at these 15 synthetic mockups. Its score is optimistic and says nothing about real SAP captures, themes, zoom levels or other languages.
- OCR confuses 0/O and 1/l in this font (P001 read as POO1, P11 as Pll). Such readings are flagged, never auto-corrected. Some short cells (item numbers, movement types) are missed, and a few wrong values are not flagged.
- Table headers can be misread (Item as ltem), which breaks the column name for every row.
- The reference file was drafted by an AI assistant from the images. A person must verify it before the scores are reported as measured against manually verified references.
- Bounding boxes have no hand-drawn reference. The "found inside its box" metric only checks that OCR can read the value inside the box, so it shares OCR's blind spots and is not a localisation (IoU) score.
- Uncertainty flags from an LLM are its own judgement and are not calibrated.
- Redaction is pattern and label based. It can miss names in free text, unlisted labels, logos, or anything OCR fails to read. It is a demonstration, not a data-loss-prevention control. Review masked images before sending real data anywhere.
- By default vendor IDs, document numbers and amounts are NOT masked; use --strict-redaction. The reference assumes the default policy.
