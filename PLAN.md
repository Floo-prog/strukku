# PLAN — VisionPsy / StrukKu (Track 01 Everyday apps)

Approved by Floo 26 Dec 2026 21:28 WIB ("Gas semua!!!"). Free only; no
deposit/fee/KTP/face-scan/X posting. Name Floo, DoraHacks `floo`, GitHub `Floo-prog`.

## Done 26 Dec 2026 (pre-window prototype — allowed by official page)
- Verified official page + model docs → VERIFICATION.md
- Built StrukKu: backends (mock/Transformers/llama-server), JSON+arithmetic
  checker, split bill, CLI; 3 fictional sample receipts; 7/7 tests pass.
- README, RESULTS.md (real runs pending), DEMO_SCRIPT.md, SUBMISSION.md draft.
- Local git repo ready to push (gh not logged in on this VM — see gates).

## Needs parent live browser (subagent has none)
1. Register: open https://dorahacks.io/hackathon/visionpsy/detail signed in as
   DoraHacks handle `floo` (email commotaja1@gmail.com) → click Register.
   Screenshot/confirm registered state. STOP if fee/KTP/face-scan appears.
2. (Jan) Submit Build in window 11 Jan 19:00 – 17 Jan 23:00 WIB: fill form from
   SUBMISSION.md, +GitHub Repo (public repo URL), +Video (public demo URL),
   answer 3 form questions (model setup / results location / difficult case).
   Leave Community Reach + host fields blank. Confirm submission listed.

## Hackathon week 11–17 Jan 2027 (meaningful improvement + real evidence)
1. Run real VisionPsy2-850M on the 3 samples (Transformers if RAM allows, else
   llama.cpp GGUF CPU). Record raw answers, timings, device in RESULTS.md.
2. Improve based on real errors (prompt tweak / extra everyday feature, e.g.
   expense CSV export) — this is the in-window build; commit with Jan dates.
3. Record ≤2-min demo per DEMO_SCRIPT.md (incl. blurry tricky case), upload
   public (YouTube unlisted/public playable without login) — upload route
   needs parent/Floo account decision; do not post to X.
4. Push public GitHub repo under Floo-prog; verify judges can open it.
5. Submit via live browser well before 17 Jan 23:00 WIB; verify listed.

## Gates / risks
- gh CLI not authenticated here; GitHub connector may create repo via parent,
  else Floo-prog login needed. No new credentials invented.
- This VM: no torch/GPU, ~1.7 GB RAM free at check → real 850M run may need
  GGUF q4 CPU path or another device; test early in window, don't fake results.
- Winner payout/KYC/Indonesia eligibility: Insufficient data / I cannot verify
  this information. Re-check if Floo wins; stop at KTP/face-scan per boundary.
- Field is competitive (aggregator claimed ~385 participants — unverified);
  only 3 paid places + Community. Honest odds: low.
