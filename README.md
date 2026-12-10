# Hate crimes in the US by race and ethnicity, 1991–2025

An interactive chart of FBI-reported hate crime incidents against racial, ethnic and ethno-religious groups in the United States. Break it down by **victim race, crime type or offender race**, filter with dropdowns (including offender ethnicity) and a year slider, click lines to highlight and compare them, and open 20 pinned events (9/11, COVID-19, October 7 and others) for details and links.

**Live site:** https://izzyt-yang.github.io/hate-crime-data/

## What's here

| Path | What it is |
|---|---|
| `data/SOURCES.md` | The data pool: every source collected or considered, with links and limits |
| `data/CATEGORIES.md` | How FBI bias and offense codes were grouped into victim groups, crime types and offender races, and why |
| `data/raw/` | The original FBI Crime Data Explorer download (1991–2025) and its methodology PDF |
| `scripts/build_data.py` | Turns the raw zip into `docs/data/hate_crimes.json` |
| `docs/` | The static site served by GitHub Pages (`index.html`, data, bundled D3) |

## Rebuild the data

When the FBI publishes a new year, download the hate crime zip from the [Crime Data Explorer](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads) into `data/raw/`, then:

```bash
pip install pandas
python3 scripts/build_data.py
```

## Preview locally

```bash
cd docs && python3 -m http.server 8000
```

## Caveats

These are crimes reported to police and passed on to the FBI, so they are a floor, not a full count. Agency participation changes from year to year, some categories start late (Sikh, Hindu and Buddhist in 2015), and counts aren't adjusted for population. See `data/CATEGORIES.md` and the notes on the site.

D3 is bundled under its ISC license (`docs/vendor/d3.LICENSE`).
