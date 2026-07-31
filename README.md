# SITUATIONAL AWARENESS: The Decade Ahead — Bilingual Archive & Prediction Tracker

**English** | [中文](README.zh-CN.md) | [Live site](https://aznikline.github.io/situational-awareness-tracker/)

An unofficial, full-text **bilingual (EN ↔ 中文) archive** of [Leopold Aschenbrenner](https://situational-awareness.ai/leopold-aschenbrenner/)'s essay series *SITUATIONAL AWARENESS: The Decade Ahead* (June 2024) — plus a **verified prediction ledger** that tracks every timestamped claim (AGI timeline, compute buildout, security, geopolitics) against public facts.

> **What you get:** all 9 essays in English and Chinese, a paragraph-alternating bilingual reader, a filterable ledger of 64 prediction records (11 fulfilled / 25 partial / 2 missed / 26 pending as of 2026-07), and a semiannual verification workflow.

## Features

- **Full English text** of all 9 essays (`out/` + merged `situational-awareness-full.md`), parsed from [situational-awareness.ai](https://situational-awareness.ai/)
- **Full Chinese translations** — paragraph-alternating EN→ZH, numbers/terms/links preserved verbatim (`translations/`, 9 files)
- **Prediction ledger** — 49 timestamped predictions → 64 records with verification status, grouped into 6 themes: capability timeline, compute & clusters, revenue & markets, security & geopolitics, governance, intelligence explosion (`prediction-ledger.md`)
- **Interactive website** (Astro + GitHub Pages): dual-pane synchronized reading (EN/ZH/dual modes), filterable ledger with search, figures gallery, check log — [live site](https://aznikline.github.io/situational-awareness-tracker/)
- **Deep dive** into chapter IIIa's compute/power/chip/revenue numbers (`03a-deep-dive.md`, Chinese)
- **Semiannual check workflow** — observable-signal map + per-cycle log (`tracking/`)

## Quick start (local build)

```bash
git clone https://github.com/aznikline/situational-awareness-tracker.git
cd situational-awareness-tracker
npm install

# regenerate site data from source markdown (translations/, prediction-ledger.md, raw/)
python3 scripts/build-data.py
python3 scripts/extract-figures.py   # downloads article figures into public/images/

npm run dev        # local dev server
npm run build      # static build -> dist/
npm run preview    # preview the build
```

Deployment: push to `main` → GitHub Actions rebuilds and deploys to GitHub Pages automatically.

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
├── public/images/                # article figures (41 images, compressed)
├── scripts/
│   ├── build-data.py             # md → site data (chapters.json, ledger.json)
│   └── extract-figures.py        # HTML → figures.json + image download
├── src/                          # Astro site source (pages, layouts, styles)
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

## Reproduction & data provenance

- `html2md.py` parses `raw/*.html` (fetched from situational-awareness.ai) into `out/*.md`
- `scripts/build-data.py` converts `translations/` and `prediction-ledger.md` into the site's JSON data
- `scripts/extract-figures.py` extracts and downloads the 41 article figures into `public/images/` (resampled; animated GIFs converted to static first frames)
- Translations were LLM-produced under a strict fidelity contract: numbers, units, percentages, proper nouns, links and footnote anchors preserved verbatim; tables translated with values intact. Curly quotes in English passages were normalized to straight quotes (no content loss).

## Disclaimer

All essay content is the work of Leopold Aschenbrenner and published at [situational-awareness.ai](https://situational-awareness.ai/). This repository is an unofficial archive for research and personal tracking; translations are machine-assisted and may contain errors. Verification statuses reflect public facts known as of 2026-07 and are **not investment advice**.
