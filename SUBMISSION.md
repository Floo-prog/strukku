# DoraHacks Build form draft (fill in window 11–17 Jan 2027)

Title: StrukKu — local Indonesian receipt reader & bill splitter (VisionPsy2)
Track: 01 · Everyday apps
Who it helps: anyone splitting warung/café bills in Indonesia who doesn't want
receipts uploaded to cloud OCR.
Reused: QVAC VisionPsy2-850M official Transformers/llama.cpp examples, prompt
pattern (image first, enable_thinking=False). Pre-window prototype: pipeline,
checker, fictional samples.
Built/improved during hackathon: [UPDATE IN JAN — real-model runs, fixes from
real errors, feature added, RESULTS.md evidence, demo video]
Model setup (form Q1): qvac/VisionPsy2-850M via [Transformers|llama.cpp GGUF
q4_k_m-imat+mmproj], greedy, strict-JSON prompt in src/strukku/backends.py,
device [UPDATE], fully local.
Results (form Q2): RESULTS.md in repo — 3 examples incl. blurry tricky case.
Difficult case (form Q3): blurry/faded receipt, printed total ≠ item sum;
want per-field confidence from VisionPsy2. [UPDATE with real answer]
Repo: [public GitHub URL under Floo-prog]  Video: [public ≤2-min URL]
Community Reach: leave blank (no public posting approved). Host: blank (online).
