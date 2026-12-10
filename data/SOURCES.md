# Data pool

Everything we collected or considered, ranked by how authoritative it is for the dashboard.

## Primary source (in this repo, used by the dashboard)

| File | What it is | Where it came from |
|---|---|---|
| `raw/fbi_cde_hate_crime_1991_2025.zip` | FBI Uniform Crime Reporting (UCR) Hate Crime Statistics: every hate crime **incident** reported by law enforcement, 1991–2025 (277,135 incidents). One row per incident, with year, date, state, agency, offense(s), bias motivation(s), offender race and ethnicity, victim type and counts. | FBI Crime Data Explorer → Documents & Downloads → "Hate Crime" bulk download. Fetched 2026-12-10 via `https://cde.ucr.cjis.gov/LATEST/s3/signedurl?key=additional-datasets/hate-crime/hate_crime.zip` |
| `raw/fbi_hate_crime_methodology.pdf` | FBI's methodology notes that ship with the download: counting rules, the 2013 bias-code changes, the NIBRS transition. | Same zip |

Why this is the backbone: it is the only national, annual, incident-level series that has **bias motivation × offense × offender race** in one place over 30+ years.

Known limitations, which the dashboard states on the page:

- **Reported crimes only.** Agency participation is voluntary and many agencies report zero. BJS estimates most hate crimes are never reported to police (see NCVS below).
- **Participation changes.** The 2021 move to NIBRS-only reporting caused a big drop in reporting agencies that year. Some of the year-to-year change is about *who reports*, not *how much hate there is*.
- **Category changes.** Anti-Sikh, Anti-Hindu, Anti-Buddhist and other faith codes start in 2015. Anti-Native Hawaiian/Pacific Islander starts in 2013. Anti-Arab exists 1991–2003, disappears 2004–2014 (folded into "Other ethnicity"), and returns in 2015.
- **Offender race** is the race of the offender group as recorded by police. About 44% of incidents have an unknown or unrecorded offender race.

## Secondary authoritative sources (context; not merged into the numbers)

| Source | Why it matters | Link |
|---|---|---|
| BJS: *Hate Crime Victimization, 2005–2019* (National Crime Victimization Survey) | A survey-based estimate of **all** hate crimes, reported or not (about 250k victimizations a year, versus about 7–8k incidents in the FBI series). Use it to remind readers the FBI series is a floor. | https://bjs.ojp.gov/library/publications/hate-crime-victimization-2005-2019 |
| BJS: *Hate Crime Recorded by Law Enforcement, 2010–2019* | BJS's analysis of the same FBI data, with its own caveats on participation. | https://bjs.ojp.gov/library/publications/hate-crime-recorded-law-enforcement-2010-2019 |
| BJS: *Federal Hate Crime Prosecutions, 2005–19* | Prosecution and outcome side of the story. | https://bjs.ojp.gov/library/publications/federal-hate-crime-prosecutions-2005-19-supplemental-tables |
| BJS hate crime topic page | Index of all BJS hate crime work. | https://bjs.ojp.gov/topics/crime/hate-crime |
| DOJ: Hate Crime Statistics | DOJ's summary of the FBI numbers, plus explanations. | https://www.justice.gov/hatecrimes/hate-crime-statistics |
| DOJ: Laws and Policies | Timeline of federal hate crime law (1968 Civil Rights Act, 2009 Shepard–Byrd Act, 2021 COVID-19 Hate Crimes Act). Used for the event markers. | https://www.justice.gov/hatecrimes/laws-and-policies |
| FBI annual *Hate Crime Statistics* reports (1995–2019) | Static published tables. Same underlying data as the CDE download. | https://ucr.fbi.gov/hate-crime |

## Community and advocacy data (named, not used for numbers)

These go deeper on specific communities than the FBI series does, but they are self-reported or use their own methods, so they can't be mixed with police counts.

| Source | Community | Link |
|---|---|---|
| Stop AAPI Hate reports (2020–) | Asian American & Pacific Islander; breaks down Chinese, Korean, Filipino, Vietnamese, South Asian and more | https://stopaapihate.org/ |
| ADL Audit of Antisemitic Incidents (1979–) | Jewish | https://www.adl.org/resources/report/audit-antisemitic-incidents-2023 |
| CAIR Civil Rights Reports | Muslim, Arab | https://www.cair.com/civil-rights-reports/ |
| Sikh Coalition: hate crime data and advocacy | Sikh (pushed the FBI to add the anti-Sikh code in 2015) | https://www.sikhcoalition.org/ |
| SAALT: *Communities on Fire* (2018) | South Asian, Muslim, Sikh, Hindu, Middle Eastern, Arab | https://saalt.org/ |
| CSUSB Center for the Study of Hate & Extremism | Fast city-level police data (for example, anti-Asian in 2020–21) | https://www.csusb.edu/hate-and-extremism-center |

> Reachability: the FBI CDE, BJS and DOJ links were fetched from this environment on 2026-12-10. The community links are listed from their public homepages and were not fetched, because this environment only allows government data hosts.
