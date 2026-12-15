# Haross Humanizer — Skill for AI Agents

**by Haross** — built by Arya "Haross" Sarrafzadeh

A general-purpose humanizer skill for AI agents (V3.1): removes 2026 AI writing tells, strips invisible Unicode watermarks and model leakage, applies voice personas, and syncs every 2–3 days against Wikipedia's **WikiProject AI Cleanup (`Wikipedia:Signs of AI writing`)**.

## Contents
- `SKILL.md` — the main agent skill (drop into `~/.claude/skills/`, `~/.gemini/config/skills/`, or any agent skills folder)
- `AGENTS.md` — operating & maintenance rules for AI agents
- `references/` — empirical scrub rules, rationale, emoji patterns, detector notes, and Wikipedia sync state
- `sub-skills/` — modular workflows (`post-audit.md`, `voice-profile.md`, `rules-explainer.md`, `detector-tester.md`, `emoji-detector.md`)
- `watermark/` — zero-dependency CLI (`clean_watermarks.py`) to strip invisible Unicode watermarks & model leakage
- `personas/` — ready-to-use voice personas (`technical-builder`, `executive-brief`, `educator-explainer`, `conversational-practitioner`)
- `scripts/check_wikipedia_updates.py` — checks `Wikipedia:Signs of AI writing` for new revisions & sections (automated every 3 days via `.github/workflows/sync-wikipedia.yml`)

## Quick Start

```bash
# Strip invisible watermarks & model leakage from a draft
python3 watermark/clean_watermarks.py --in-place draft.md

# Preserve Persian/Arabic ZWNJ while cleaning watermarks
python3 watermark/clean_watermarks.py --keep-persian-zwnj --in-place article_fa.md

# Check Wikipedia:Signs_of_AI_writing for new patterns
python3 scripts/check_wikipedia_updates.py
```

## Topics
humanizer, ai-agents, skill, system-prompts, content, watermark-remover, ai-cleanup

## License
MIT License — see [LICENSE](LICENSE).
