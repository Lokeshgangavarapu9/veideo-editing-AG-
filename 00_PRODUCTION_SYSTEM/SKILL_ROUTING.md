# Skill Routing & Tool Policy v2.1 (Closed-Loop Studio)

| Loop Stage / Need | Use | Do NOT Add / Do NOT Do |
| :--- | :--- | :--- |
| **Stage 0: Analytics & 20-Video Audit** | `youtube-analytics-agent` (`py -3.11`), `07_youtube_analytics/data/videos.json`, `experiments.json` | Guessing performance or repeating the last video's grammar/hook |
| **Stage 1–2: Dual-Route Research** | `research` (`ROUTE_1_VISUAL_QUALITY.md` + `ROUTE_2_AI_CONTENT_NEWS.md` strictly isolated during research) | Mixing visual-craft refs with AI-news demand refs before the Merge Gate |
| **Stage 3: Merge Gate & Storyboard** | `gate-reviewer-agent` (Gate 1) + User `APPROVE` | Building `segments.json` or `index.html` before Merge Gate + Claim/Rights Ledger + `APPROVE` |
| **Stage 4a: Unified Motion & Audio Build** | `video-studio-director`, `04_projects/_lib/motion.js` (v2.0), `captions.js` (v2.0), `music` (`tts_kokoro.py`), `ffmpeg-skill` | 50/50 beige split-screens, raw Three.js primitives, scraped clips with edge text, banned BGM tracks |
| **Stage 4b: Evidence-Only Draft QC** | `gate-reviewer-agent` (Gate 2) + `qa_gate.py --draft` + `EVIDENCE_QC_AND_BUDGET.md` | Self-marking `PASS` without contact sheet, safe-zone mask, 390px preview, and measured LUFS |
| **Stage 5–6: Critic & Post-Publish Loop** | `reel-critic-agent`, `learn`, `youtube-analytics-agent` (`--register`) | Ending at export without logging all 13 experiment fields into `experiments.json` |

## Storage & Tooling Guardrails
- Keep total workspace strictly **`< 10 GB`** (`auto_cleanup.py --keep 5`; per-project `assets/ <= 120 MB`; draft `<= 8 MB`; final Short `<= 40 MB`).
- Never install local LLMs, Whisper, ONNX stem separation, Blender packs, or bulk channel downloads.
