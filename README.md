# Haross Humanizer

[![CI](https://github.com/AriyaSrfZ/haross-humanizer/actions/workflows/ci.yml/badge.svg)](https://github.com/AriyaSrfZ/haross-humanizer/actions/workflows/ci.yml)
[![Wikipedia Sync](https://github.com/AriyaSrfZ/haross-humanizer/actions/workflows/sync-wikipedia.yml/badge.svg)](https://github.com/AriyaSrfZ/haross-humanizer/actions/workflows/sync-wikipedia.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A general-purpose **AI writing humanizer skill, watermark cleaner, and voice-persona toolkit** for AI agents and writers—grounded in Wikipedia's **WikiProject AI Cleanup (`Wikipedia:Signs of AI writing`)** and 2025–2026 stylometry research.

## Why This Exists

Most "humanizer" prompts make text *worse* by forcing choppy staccato fragments, banning every em dash, or inserting fake vulnerability. **Haross Humanizer (V3.1)** uses paragraph-level **tell density** instead of blind delete-lists, strips invisible Unicode watermarks and model leakage, applies real voice personas, and checks `Wikipedia:Signs of AI writing` every 3 days for newly cataloged patterns.

## 5-Pass Pipeline

1. **Pass 0 — Watermark & Leakage Scrub:** Strip invisible Unicode watermarks (`U+200B`, `U+2060`, `U+FEFF`, non-ASCII spaces) and tool-call artifacts (`oaicite`, `contentReference`, `turn0search*`). Supports `--keep-persian-zwnj`.
2. **Pass 1 — SCRUB:** Score AI vocabulary per paragraph (`references/scrub-rules.md`); rewrite at 3+ markers, leave natural singletons alone.
3. **Pass 2 — RHYTHM:** Fix machine-flat cadence without manufacturing artificial one-word fragments.
4. **Pass 3 — FINGERPRINT & PERSONA:** Apply a voice persona from `personas/` and ground claims in concrete, dated facts.
5. **Pass 4 — OVER-CORRECTION GUARD:** Ensure edits didn't introduce a "humanizer" fingerprint.

## Quick Start

### 1. Use as an AI Agent Skill
Copy `SKILL.md`, `references/`, `sub-skills/`, `watermark/`, and `personas/` into your agent's skills folder (`~/.claude/skills/haross-humanizer/` or `~/.gemini/config/skills/haross-humanizer/`).

### 2. Strip Watermarks & Leakage from the CLI
```bash
# Clean a draft in place
python3 watermark/clean_watermarks.py --in-place draft.md

# Preserve Persian/Arabic ZWNJ (U+200C)
python3 watermark/clean_watermarks.py --keep-persian-zwnj --in-place article_fa.md

# Fail CI if invisible watermarks are detected
python3 watermark/clean_watermarks.py --check draft.md
```

### 3. Sync with Wikipedia Every 2–3 Days
```bash
python3 scripts/check_wikipedia_updates.py
```
Automated via [`.github/workflows/sync-wikipedia.yml`](.github/workflows/sync-wikipedia.yml) every 3 days.

## Repository Layout

| Path | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | Main agent skill definition & modes (`forensic`, `strict`, `aesthetic`, `audit`, `profile`, `--update`) |
| [`AGENTS.md`](AGENTS.md) | Operating & maintenance guidelines for AI agents |
| [`watermark/`](watermark/) | Zero-dependency Unicode watermark & model leakage CLI |
| [`personas/`](personas/) | Drop-in voice personas (`technical-builder`, `executive-brief`, `educator-explainer`, `conversational-practitioner`) |
| [`references/`](references/) | Empirical scrub rules, rationale, detector notes, and Wikipedia sync state |
| [`sub-skills/`](sub-skills/) | Modular audit, voice-profile, and rule-explainer workflows |
| [`scripts/`](scripts/) | Wikipedia `Signs of AI writing` revision & section sync tool |

## License
MIT — see [LICENSE](LICENSE).
