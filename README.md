# SITUATIONAL AWARENESS: The Decade Ahead — Archive & Prediction Tracker

**English** | [中文](README.zh-CN.md)

Unofficial archive and long-term prediction-tracking project for [Leopold Aschenbrenner](https://situational-awareness.ai/leopold-aschenbrenner/)'s essay series *SITUATIONAL AWARENESS: The Decade Ahead* (June 2024, [situational-awareness.ai](https://situational-awareness.ai/)).

## What this is

- **Full English text** of all 9 essays, parsed from the official site (`out/`, plus a merged copy `situational-awareness-full.md`)
- **Full bilingual EN→ZH translations** — paragraph-alternating (English paragraph followed by its Chinese translation), numbers/terms/links preserved verbatim (`translations/`)
- **Prediction ledger** — 49 timestamped predictions extracted from the series, verified against public facts as of 2026-07: 11 ✅ / 25 ⚠️ / 2 ❌ / 26 ⏳ (`prediction-ledger.md`)
- **Deep dive** on the compute/power/chip/revenue numbers of chapter IIIa (`03a-deep-dive.md`)
- **Long-term check workflow** — semiannual verification cycle (`tracking/`)

## Repo structure

```
.
├── README.md / README.zh-CN.md   # bilingual entry points
├── out/                          # English source text (9 essays, markdown)
├── situational-awareness-full.md # merged English full text
├── translations/                 # EN↔ZH paragraph-alternating (9 files, *.zh.md)
├── prediction-ledger.md          # 64 prediction records w/ status as of 2026-07
├── 03a-deep-dive.md              # IIIa numbers deep dive (Chinese)
├── tracking/
│   ├── signals.md                # pending predictions → observable indicators
│   └── check-status.md           # check log (first record: 2026-07-31)
├── raw/                          # original HTML fetched from the site
└── html2md.py                    # HTML → markdown parser (reproducibility)
```

## Contents

| File | What |
|---|---|
| [prediction-ledger.md](prediction-ledger.md) | 49 predictions → 64 records, status as of 2026-07, grouped A–F |
| [03a-deep-dive.md](03a-deep-dive.md) | chapter IIIa: cost/power/chip/revenue chains, assumptions, post-hoc verification |
| [tracking/signals.md](tracking/signals.md) | pending (⏳/⚠️) predictions mapped to observable indicators + intelligence-explosion early-warning list |
| [tracking/check-status.md](tracking/check-status.md) | per-cycle check log |
| [out/00-introduction.md](out/00-introduction.md) … [out/05-parting-thoughts.md](out/05-parting-thoughts.md) | English source, chapter by chapter |
| [translations/*.zh.md](translations/) | bilingual translations, paragraph-alternating |

## Check workflow (semiannual — January / July)

1. Collect signals per `tracking/signals.md` (cite sources; no recollection-based claims)
2. Update statuses in `prediction-ledger.md`
3. Append a record to `tracking/check-status.md` (scope, summary, new events, next-check focus)

Next check: **2027-01** (focus: AGI-timeline half-way signals, #18 cluster cost, #29 $100B revenue milestone, #43 The Project form).

## Reproduction

`html2md.py` parses `raw/*.html` into `out/*.md`:

```
python3 html2md.py raw/ out/
```

Translations were produced with an LLM under a strict fidelity contract (numbers, units, percentages, proper nouns, links, footnote anchors preserved; tables translated with values intact). Note: curly quotes in English passages were normalized to straight quotes (no content loss).

## Disclaimer

All essay content is the work of Leopold Aschenbrenner and published at [situational-awareness.ai](https://situational-awareness.ai/). This repository is an unofficial archive for research and personal tracking; translations are machine-assisted and may contain errors. Verification statuses reflect public facts known as of 2026-07 and are not investment advice.
