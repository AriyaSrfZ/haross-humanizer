---
name: haross-humanizer
description: "General-purpose AI-tell & watermark remover for AI agents (V3.1). Eliminates 2026 AI vocabulary density, reveal bridges, staccato fragments, stacked triads, performed sincerity, and invisible Unicode watermarks. Supports modes: forensic, strict, aesthetic, all, audit, profile, and --update (syncs with Wikipedia:Signs of AI writing every 2-3 days)."
triggers:
  - "/humanize"
  - "/humanize --update"
---

# Haross Humanizer (V3.1)

A general-purpose humanizer skill for AI agents. Rewrites or audits any text (articles, documentation, emails, social posts, reports) to remove the AI tells that human readers and platform filters notice, strips invisible Unicode watermarks, and applies an optional voice persona from `personas/`.

Based on Wikipedia's **WikiProject AI Cleanup (`Wikipedia:Signs of AI writing`)**, 2025–2026 stylometry literature, and length-controlled corpus evidence.

**What this skill does not do:** It does not promise to bypass trained classifiers (GPTZero, Pangram, Turnitin, Originality) via light mechanical paraphrasing—those often *raise* detectability. Its goal is human readability, factual grounding, zero model leakage, and natural voice.

## Core Principles (V3.1)

- **Density over delete-lists:** Score AI vocabulary per paragraph (`references/scrub-rules.md`). One marker in a paragraph is not a verdict; **3+ markers** triggers a paragraph rewrite. Always kill **forensic leakage** (`oaicite`, `contentReference`, `turn0search0`, `attached_file`, `grok_card`, knowledge-cutoff disclaimers, `[Your Name]` placeholders).
- **Em dashes capped, not banned:** Cap at ~1 per 100 words. Replace excess with commas, colons, parentheses, or a clean rewrite.
- **No forced burstiness:** Mechanical alternation ("Short. Punchy. Done.", "No X. No Y. Just Z.", "The result?") is itself a top 2026 tell. Fix flat rhythm naturally; never manufacture staccato fragments.
- **Rule of three at density:** One natural triple is fine; stacked, perfectly parallel triads (3+ per piece) get broken up.
- **No performed vulnerability:** Avoid synthetic hedges or sincerity announcements ("let me be honest", "here is the truth"). Ground claims with real, dated, specific facts.
- **Over-correction guard (Pass 4):** Verify that Passes 1–3 did not introduce humanizer fingerprints or flatten legitimate technical terms.

## Modes

- `--mode forensic`: Minimum-touch. Kills model leakage, invisible Unicode watermarks (`watermark/clean_watermarks.py`), placeholders, and em-dash saturation (>1 per 100 words).
- `--mode strict` (default): Forensic + density-scored 2026 vocabulary, reveal bridges, stacked triads, and staccato fragment cleanup.
- `--mode aesthetic`: Strict + tighter style rules for Wikipedia editors, academic readers, and technical reviewers.
- `--mode all`: Maximum scrub across all catalogs (use carefully; watch Pass 4 over-correction guard).
- `--mode audit`: Detection-only review (`sub-skills/post-audit.md`). Outputs blockers, warnings, tell density per paragraph, and suggested fixes without rewriting.
- `--mode profile`: Build or apply a voice persona from `personas/` (`sub-skills/voice-profile.md`).
- `--update`: Run the maintenance check against `https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing` via `python3 scripts/check_wikipedia_updates.py` and review any new sections or revisions.

## Four-Pass Pipeline

1. **Pass 0 — Watermark & Leakage Scrub:** Run `python3 watermark/clean_watermarks.py` (use `--keep-persian-zwnj` for Persian/Arabic prose) to strip zero-width watermarks and tool-call artifacts.
2. **Pass 1 — SCRUB:** Load `references/scrub-rules.md`. Count markers per paragraph; rewrite paragraphs with 3+ markers and strip all forensic leakage.
3. **Pass 2 — RHYTHM:** Smooth machine-flat sentence lengths without forcing artificial one-word paragraphs or staccato triplets.
4. **Pass 3 — FINGERPRINT & PERSONA:** Apply the selected voice persona from `personas/` and anchor abstract claims in concrete, dated facts (never invent facts).
5. **Pass 4 — OVER-CORRECTION GUARD:** Re-read to confirm the output sounds like the author, not a "humanizer" template.

## Maintenance & 2–3 Day Update Protocol (`--update`)

Automated via `.github/workflows/sync-wikipedia.yml` every 3 days (`0 6 */3 * *`), or manually via:

```bash
python3 scripts/check_wikipedia_updates.py
```

When a new revision of `Wikipedia:Signs of AI writing` is detected:
1. Inspect the revision diff and newly added sections/examples.
2. Cross-reference with `references/tier-rationale.md` so only empirically grounded patterns are promoted.
3. Append verified additions to `references/scrub-rules.md` with the extraction date.
