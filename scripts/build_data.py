"""Build the dashboard dataset from the FBI hate crime bulk download.

Reads  data/raw/fbi_cde_hate_crime_1991_2025.zip
Writes docs/data/hate_crimes.json

Output is a compact cube of *incident* counts keyed by
(year, month, victim-race bitmask, offense-category bitmask, offender race,
offender ethnicity).
Bitmasks let the browser count each incident once, even when an incident has
several biases or several offenses, so any filter combination is exact.

Category definitions live in data/CATEGORIES.md; keep the two in sync.
"""
import io
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/fbi_cde_hate_crime_1991_2025.zip"
OUT = ROOT / "docs/data/hate_crimes.json"

# ---- Victim race (order = bit position = rough US population rank) --------
# Population figures are approximate (see data/CATEGORIES.md) and only set the
# display order; "Other" is always last.
VICTIM_GROUPS = [
    # id, label, approx US population (millions), FBI bias codes, first year the code exists
    ("white", "White", 204, ["Anti-White"], 1991),
    ("hispanic", "Hispanic / Latino", 62, ["Anti-Hispanic or Latino"], 1991),
    ("black", "Black / African American", 41, ["Anti-Black or African American"], 1991),
    ("multi", "Multiple races", 34, ["Anti-Multiple Races, Group"], 1991),
    ("asian", "Asian", 20, ["Anti-Asian"], 1991),
    ("jewish", "Jewish", 7.5, ["Anti-Jewish"], 1991),
    ("aian", "American Indian / Alaska Native", 3.7, ["Anti-American Indian or Alaska Native"], 1991),
    ("arab", "Arab", 3.5, ["Anti-Arab"], 1991),
    ("muslim", "Muslim", 3.5, ["Anti-Islamic (Muslim)"], 1991),
    ("hindu", "Hindu", 2.5, ["Anti-Hindu"], 2015),
    ("buddhist", "Buddhist", 2.0, ["Anti-Buddhist"], 2015),
    ("nhpi", "Native Hawaiian / Pacific Islander", 0.7, ["Anti-Native Hawaiian or Other Pacific Islander"], 2013),
    ("sikh", "Sikh", 0.5, ["Anti-Sikh"], 2015),
    ("other", "Other race / ethnicity / ancestry", None, ["Anti-Other Race/Ethnicity/Ancestry"], 1991),
]
BIAS_TO_BIT = {b: i for i, g in enumerate(VICTIM_GROUPS) for b in g[3]}

# ---- Offense categories ---------------------------------------------------
OFFENSES = [
    ("intimidation", "Intimidation", "person", ["Intimidation"]),
    ("simple_assault", "Simple assault", "person", ["Simple Assault"]),
    ("agg_assault", "Aggravated assault", "person", ["Aggravated Assault"]),
    ("homicide", "Murder & manslaughter", "person",
     ["Murder and Nonnegligent Manslaughter", "Negligent Manslaughter"]),
    ("sexual", "Sexual violence", "person",
     ["Rape", "Sodomy", "Sexual Assault With An Object", "Criminal Sexual Contact",
      "Statutory Rape", "Incest"]),
    ("robbery", "Robbery", "person", ["Robbery"]),
    ("vandalism", "Vandalism & property damage", "property",
     ["Destruction/Damage/Vandalism of Property"]),
    ("arson", "Arson", "property", ["Arson"]),
    ("theft", "Burglary & theft", "property",
     ["Burglary/Breaking & Entering", "All Other Larceny", "Theft From Motor Vehicle",
      "Shoplifting", "Theft From Building", "Motor Vehicle Theft",
      "Theft of Motor Vehicle Parts or Accessories", "Pocket-picking", "Purse-snatching",
      "Theft From Coin-Operated Machine or Device", "Stolen Property Offenses"]),
    ("other", "Other offenses", "other", []),  # everything else
]
OFF_TO_BIT = {o: i for i, g in enumerate(OFFENSES) for o in g[3]}
OTHER_OFF_BIT = len(OFFENSES) - 1

# ---- Offender race (rough US population rank) -----------------------------
OFFENDER_RACES = [
    ("white", "White", 204, ["White"]),
    ("black", "Black / African American", 41, ["Black or African American"]),
    ("multi", "Multiple races", 34, ["Multiple"]),
    ("asian", "Asian", 20, ["Asian"]),
    ("aian", "American Indian / Alaska Native", 3.7, ["American Indian or Alaska Native"]),
    ("nhpi", "Native Hawaiian / Pacific Islander", 0.7, ["Native Hawaiian or Other Pacific Islander"]),
    ("unknown", "Unknown / not recorded", None, ["Unknown", "Not Specified"]),
]
# ---- Offender ethnicity (a separate FBI field; real data from about 2016) ---
OFFENDER_ETHNICITIES = [
    ("hispanic", "Hispanic / Latino", ["Hispanic or Latino"]),
    ("nonhispanic", "Not Hispanic / Latino", ["Not Hispanic or Latino"]),
    ("mixed", "Mixed group", ["Multiple"]),
    ("unknown", "Not recorded", ["Unknown", "Not Specified"]),
]
OETH_TO_IDX = {e: i for i, g in enumerate(OFFENDER_ETHNICITIES) for e in g[2]}
ORACE_TO_IDX = {r: i for i, g in enumerate(OFFENDER_RACES) for r in g[3]}


def main() -> None:
    with zipfile.ZipFile(RAW) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv"))
        df = pd.read_csv(io.BytesIO(z.read(name)), low_memory=False,
                         usecols=["data_year", "incident_date", "bias_desc",
                                  "offense_name", "offender_race", "offender_ethnicity"])
    total_incidents = len(df)

    cube: Counter = Counter()
    unmapped_off: Counter = Counter()
    cols = ["data_year", "incident_date", "bias_desc", "offense_name", "offender_race", "offender_ethnicity"]
    for year, date, bias, off, orace, oeth in df[cols].itertuples(index=False):
        vmask = 0
        for b in str(bias).split(";"):
            if b in BIAS_TO_BIT:
                vmask |= 1 << BIAS_TO_BIT[b]
        if not vmask:
            continue  # incident has no race/ethnicity/ethno-religious bias
        omask = 0
        for o in str(off).split(";"):
            bit = OFF_TO_BIT.get(o)
            if bit is None:
                unmapped_off[o] += 1
                bit = OTHER_OFF_BIT
            omask |= 1 << bit
        month = int(str(date)[5:7])
        cube[(int(year), month, vmask, omask, ORACE_TO_IDX.get(orace, 6), OETH_TO_IDX.get(oeth, 3))] += 1

    years = sorted({k[0] for k in cube})
    rows = [[y - years[0], m, v, o, r, e, n] for (y, m, v, o, r, e), n in sorted(cube.items())]
    out = {
        "source": "FBI UCR Hate Crime Statistics, Crime Data Explorer bulk download (1991-2025)",
        "unit": "incidents",
        "yearStart": years[0],
        "yearEnd": years[-1],
        "victimGroups": [dict(id=g[0], label=g[1], popM=g[2], fbi=g[3], since=g[4])
                         for g in VICTIM_GROUPS],
        "offenses": [dict(id=g[0], label=g[1], family=g[2], fbi=g[3]) for g in OFFENSES],
        "offenderRaces": [dict(id=g[0], label=g[1], popM=g[2], fbi=g[3]) for g in OFFENDER_RACES],
        "offenderEthnicities": [dict(id=g[0], label=g[1], fbi=g[2]) for g in OFFENDER_ETHNICITIES],
        "columns": ["yearOffset", "month", "victimMask", "offenseMask", "offenderRace", "offenderEthnicity", "incidents"],
        "rows": rows,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, separators=(",", ":")))
    kept = sum(cube.values())
    print(f"incidents in file: {total_incidents:,}; kept (race/ethnic/ethno-religious bias): {kept:,}",
          file=sys.stderr)
    print(f"cube rows: {len(rows):,}; output {OUT.stat().st_size/1e6:.2f} MB", file=sys.stderr)
    print("offenses mapped to 'Other':", unmapped_off.most_common(), file=sys.stderr)


if __name__ == "__main__":
    main()
