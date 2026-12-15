# AI Agent Guidelines — Haross Humanizer

This repository is designed to be dropped directly into an AI agent's skills directory (`~/.claude/skills/`, `~/.gemini/config/skills/`, or equivalent) and maintained continuously.

## Operating Rules for Agents

1. **Preserve Meaning & Technical Accuracy:** Never invent facts, metrics, or citations to make text "sound human." Ask for a real dated fact or keep the original claim intact.
2. **Respect Evidence Tiers:** Use `references/scrub-rules.md` and `references/tier-rationale.md`. Score AI vocabulary by **paragraph density** (3+ markers triggers a rewrite; a single marker in a paragraph is not a verdict unless it is forensic leakage).
3. **Never Manufacture Burstiness:** Do not force choppy fragments ("Short. Punchy. Done.") or zero out em dashes. Fix machine-flat rhythm naturally; cap em dashes around 1 per 100 words.
4. **Apply Voice Personas Cleanly:** When a persona is requested or matched, load it from `personas/<name>.md` and apply its tone/cadence without introducing banned AI tells.
5. **Run Watermark Cleaning Before/After:** Use `python3 watermark/clean_watermarks.py` to strip zero-width characters, invisible Unicode watermarks, and model leakage tokens (`oaicite`, `contentReference`, `turn0search0`). For Persian/Arabic text, preserve legitimate ZWNJ (`U+200C`) with `--keep-persian-zwnj`.
6. **Keep Patterns Fresh (Every 2–3 Days):**
   - Check `references/wikipedia-sync-state.json` and run `python3 scripts/check_wikipedia_updates.py` (or `/humanize --update`).
   - Review changes in `Wikipedia:Signs of AI writing` and WikiProject AI Cleanup before appending new patterns to `references/scrub-rules.md` with an ISO date stamp.
   - Never overwrite `CHANGELOG` or remove evidence citations without verification.
