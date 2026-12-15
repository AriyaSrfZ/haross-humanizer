# Contributing to Haross Humanizer

Contributions that strengthen empirical AI-tell detection, watermark removal, or voice personas are welcome.

1. Keep `SKILL.md` and `references/scrub-rules.md` grounded in verifiable stylometry or `Wikipedia:Signs of AI writing` revisions—avoid unverified "AI detector hack" claims.
2. Run `python3 -m unittest discover -s tests -v` before opening a PR.
3. Run `python3 watermark/clean_watermarks.py --check` on any new documentation files.
