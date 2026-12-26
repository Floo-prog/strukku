# Demo video script (≤2:00, incl. tricky case) — record in hackathon week with REAL model

0:00–0:15 Hook: "Splitting a warung bill means typing every item — or uploading
your receipt to a cloud OCR. StrukKu reads it locally with VisionPsy2-850M."
Show samples/warung_clean.png.
0:15–0:50 Run: `PYTHONPATH=src python3 -m strukku.cli samples/warung_clean.png
--backend llama --split Floo,A,B` — point at raw model JSON, then checked
result, ✓ arithmetic, split amounts. State device + model version on screen.
0:50–1:15 Tax+discount: run cafe_tax.png; show discount/PB1 handled, total 36,630.
1:15–1:45 Tricky case: warung_blurry.png (blurred, faded, printed total wrong).
Show the ⚠ mismatch flag: "The model read 46,000; items sum to 49,000.
StrukKu refuses to silently trust it — a human confirms." This is the
difficult case for Research (want per-field confidence).
1:45–2:00 Close: repo link, setup commands in README, RESULTS.md path,
"100% local, no receipt leaves the device."
Rules: public link, plays without login; no personal data; fictional receipts only.
