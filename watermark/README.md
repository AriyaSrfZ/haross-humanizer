# Watermark & Model Leakage Cleaner

Zero-dependency Python CLI (`clean_watermarks.py`) that detects and strips:
- Invisible Unicode watermarks (`U+200B`, `U+200C`, `U+200D`, `U+2060`, `U+FEFF`, `U+00AD`, directional marks)
- Non-standard Unicode spaces (`U+00A0`, `U+202F`, `U+2002`–`U+200A`) normalized to ASCII space
- Model tool-call leakage (`oaicite`, `contentReference[...]`, `turn0search*`, `grok_card`)

## Usage

```bash
# Clean from stdin
cat draft.md | python3 watermark/clean_watermarks.py > clean.md

# Check a file in CI (exits 1 if watermarks found)
python3 watermark/clean_watermarks.py --check draft.md

# Clean Persian/Arabic text while preserving legitimate ZWNJ (U+200C)
python3 watermark/clean_watermarks.py --keep-persian-zwnj --in-place article_fa.md
```
