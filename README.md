# StrukKu — local receipt reader with QVAC VisionPsy2

**VisionPsy Hackathon: Build Agents That See (DoraHacks) — Track 01 · Everyday apps**
Builder: Floo (DoraHacks handle `floo`, GitHub `Floo-prog`)

Indonesians photograph warung/café receipts to split bills and track spending,
but typing items by hand is slow and cloud OCR means uploading private receipts.
StrukKu runs **QVAC VisionPsy2-850M entirely locally**: photo in → structured
JSON out → an arithmetic checker validates every line before you trust it →
equal split for the table. When the model (or the printed receipt) is wrong,
StrukKu flags the mismatch instead of silently accepting it.

## How VisionPsy2 is used
- Model: `qvac/VisionPsy2-850M` (Transformers) or `qvac/VisionPsy2-850M-GGUF`
  (llama.cpp `llama-server`), per the official
  [tether-ai-research/qvac-visionpsy2](https://github.com/tether-ai-research/qvac-visionpsy2)
  examples. Image is placed before the question, `enable_thinking=False`,
  greedy decoding — as the official example shows.
- Prompt (in `src/strukku/backends.py`): asks for strict JSON with merchant,
  date, items, subtotal, tax, discount, total; unreadable fields must be `null`;
  no invented items.
- Our code around it: tolerant JSON/number parsing (incl. Indonesian
  `49.000` format), per-line and total arithmetic validation, human-correction
  warnings, bill splitting. The checker is separate from the model call.

## Run it

Offline demo/tests (no model download, canned answers — clearly labelled mock):
```bash
python3 scripts/make_samples.py
PYTHONPATH=src python3 -m strukku.cli samples/warung_clean.png --backend mock --split Floo,A,B
PYTHONPATH=src python3 -m strukku.cli samples/warung_blurry.png --backend mock   # tricky case
python3 -c "import tests.test_strukku as t; [f() for k,f in vars(t).items() if k.startswith('test_')]; print('ok')"
```

Real model, option A — Transformers (official reference path):
```bash
pip install -r requirements-model.txt   # transformers>=5.9, torch>=2.4, torchvision
PYTHONPATH=src python3 -m strukku.cli samples/warung_clean.png --backend transformers
```

Real model, option B — llama.cpp GGUF (lighter, CPU-friendly), following the
official repo's `llama-cpp-inference` scripts:
```bash
git clone https://github.com/tether-ai-research/qvac-visionpsy2.git
cd qvac-visionpsy2/llama-cpp-inference
BACKEND=cpu ./scripts/build.sh && ./scripts/download.sh   # VisionPsy2-850M GGUF pair
# start llama-server with the downloaded model + mmproj on 127.0.0.1:8080
# (see that repo's README for exact flags: --jinja, image token settings)
PYTHONPATH=src python3 -m strukku.cli samples/warung_clean.png --backend llama
```

## Layout
- `src/strukku/backends.py` — mock / Transformers / llama-server backends + prompt
- `src/strukku/core.py` — parsing, arithmetic validation, split, rendering
- `src/strukku/cli.py` — CLI
- `samples/` — 3 fictional receipts (clean, tax+discount, blurry/tricky) + mock answers
- `tests/test_strukku.py` — 7 tests, stdlib only
- `RESULTS.md` — track test results (real-model runs added during hackathon week)

## Honesty note
Prototype scaffolding was built before the submission window (official page
allows early prototypes; the submitted project must be new or meaningfully
improved 11–17 Jan 2027). Mock answers are **not** model output. Real
VisionPsy2 runs, timings and errors will be recorded in `RESULTS.md` during
hackathon week before submission. All sample receipts are fictional.
