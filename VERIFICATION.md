# VERIFICATION — VisionPsy Hackathon (checked 26 Dec 2026, WIB)

## Official source
- DoraHacks event page: https://dorahacks.io/hackathon/visionpsy/detail
  (fetched via browser.open 26 Dec 2026; page crawl stamp 2026-12-24 19:26 UTC)
- Model docs: https://raw.githubusercontent.com/tether-ai-research/qvac-visionpsy2/main/README.md
  (official tether-ai-research repo, fetched same day)

## Verified from official DoraHacks page
- Name: "VisionPsy Hackathon: Build Agents That See", 11–17 Jan 2027, Online, submit on DoraHacks.
- Build with QVAC VisionPsy2; photo/document/screenshot Q&A; show usage + model mistakes.
- Early start allowed: team, plan, test model, datasets, prototype before 11 Jan.
  During 11–17 Jan must build new or meaningfully improve; unchanged earlier project not allowed.
- Enter: (1) Register on the page (sign in + Register), (2) pick one track,
  (3) Submit Build between 11 Jan 12:00 UTC and 17 Jan 16:00 UTC with code,
  public demo ≤2 min, test results.
- WIB conversion (date command, Asia/Jakarta): open **Mon 11 Jan 2027 19:00 WIB**,
  close **Sun 17 Jan 2027 23:00 WIB**. Judging planned 18–19 Jan.
- Tracks: 01 Everyday apps / 02 Computer use (local, fictional data, no fixed
  coordinates/hidden data/live accounts) / 03 Fine-tuning for games (LoRA).
  All tracks compete for same three places.
- Other models/tools allowed (e.g. TranscribePsy, BotPsy optional).
- Submit: project description (who it helps, reused vs built), required demo
  video ≤2 min incl. one tricky case, public link plays without login
  (YouTube recommended; +Video beside +GitHub Repo on Build form),
  GitHub/GitLab/Bitbucket link judges can open with setup/run commands, device,
  model version, prompt; results link/file (e.g. RESULTS.md) with tricky case:
  expected vs VisionPsy2 returned vs improvement wanted.
- Everyday-apps results: 3 examples incl. one blurry/incomplete/confusing;
  image, expected, original model answer, final result, corrections marked.
- Prizes: 2,750 USDT builder pool = 1st 1,250 / 2nd 750 / 3rd 500 USDT +
  Community Reach 250 USDT (public link showing someone trying/building/
  feedback; likes/views alone don't decide). X/LinkedIn sharing optional.
- Online-only entry can win; local gatherings (Georgia, Italy, Kenya, Panama,
  South Africa being explored) don't affect score.
- Judging /100: task 40, VisionPsy2 contribution 25, reproducibility 20,
  difficult cases 10, demo clarity 5. Tie-break: task, then reproducibility.
- Host support up to 1,500 USDT; host identity check (KYC) mentioned ONLY for
  local-gathering hosts ("Ask the team privately about the required identity
  check (KYC)"), not for online builders on this page.
- Help: Victor on DoraHacks / Tether Developer Hub Discord #visionpsy-hackathon.

## Verified from official model repo
- VisionPsy2-850M (best quality) + 490M; HF qvac/VisionPsy2-850M (BF16) and
  qvac/VisionPsy2-850M-GGUF (q4_k_m-imat recommended + Q8_0 mmproj).
- Stock transformers/vLLM/llama.cpp, no custom code; GGUF also on QVAC SDK.
- Transformers: Python ≥3.10, transformers>=5.9, PyTorch ≥2.4, torchvision;
  AutoModelForImageTextToText + AutoProcessor, image before text,
  enable_thinking=False, greedy (do_sample=False) in example.
- llama.cpp: official scripts build (BACKEND=cpu supported) + download GGUF pair.

## NOT stated on official page → Insufficient data / I cannot verify this information.
- Entry fee/deposit: none mentioned on page (no fee stated ≠ verified free;
  but no payment step described in How-to-enter).
- Builder payout method/chain, winner KYC (KTP/face scan), tax forms.
- Indonesia eligibility / country exclusions; age limit; AI-use policy
  (beyond other-models-allowed); team size limits.
→ Gate decision: proceed with free build + register; STOP and re-check with
Floo if register/submit/payout ever asks fee, deposit, KTP upload or face scan.
Community Reach skipped unless Floo approves public posting (no X posting).

## Aggregator cross-check (not relied on)
HackathonRadar/AINave matched official prize/dates/tracks. CompeteHub erred
("top three in each track") — official: same three places for all tracks.
