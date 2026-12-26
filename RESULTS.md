# RESULTS — Track 01 · Everyday apps

Status: **pre-window prototype (26 Dec 2026).** Real VisionPsy2 runs below are
PENDING and must be executed + timestamped during 11–17 Jan 2027 before
submission. Mock rows prove the pipeline/checker only; they are not model scores.

Device (prototype): Linux VM, 4 CPU, ~7.8 GB RAM, Python 3.12.3, no GPU,
no torch installed — real model not yet run on this device.
Model intended: qvac/VisionPsy2-850M (Transformers) or -GGUF q4_k_m-imat + mmproj (llama.cpp).
Prompt: see `src/strukku/backends.py` (strict JSON, null for unreadable).

| # | Example | Expected | Model answer | Final result | Correction? |
|---|---------|----------|--------------|--------------|-------------|
| 1 | samples/warung_clean.png (clean) | total 49000 IDR, 3 items | PENDING real run (mock: exact match, checks pass) | — | — |
| 2 | samples/cafe_tax.png (tax+discount) | subtotal 37000, discount 3700, tax 3330, total 36630 | PENDING real run (mock: exact match, checks pass) | — | — |
| 3 | samples/warung_blurry.png (blurry/faded, printed total 46000 ≠ items 49000) | checker must flag mismatch | PENDING real run (mock: flagged `49,000 ≠ printed total 46,000`) | human confirms correct total | yes — by design |

## Tricky case (for Research)
Blurry/faded receipt where the printed total disagrees with the item lines.
Expected: app surfaces the mismatch. What we'd like improved: model should
report per-field confidence / mark faded digits as uncertain instead of
returning a confident wrong total. (Update with the real model answer in Jan.)

## What might still go wrong
Handwritten receipts, crumpled/angled photos, mixed languages, items with
wrapped names, and totals in words. Mitigation: arithmetic checker + null
fields + human correction, never silent trust.
