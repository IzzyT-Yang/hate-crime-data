# Category decisions

Code: `scripts/build_data.py`. All counts are **incidents**. An incident with two biases (for example anti-Black and anti-Jewish) counts once under each group, but only once in any total.

## 1. Victim race ("who was targeted")

On the site, the 14 groups are one flat list called **Victim race**, ranked by approximate US population (White ~204M, Hispanic / Latino ~62M, Black ~41M, Multiple races ~34M, Asian ~20M, Jewish ~7.5M, American Indian / Alaska Native ~3.7M, Arab ~3.5M, Muslim ~3.5M, Hindu ~2.5M, Buddhist ~2M, Native Hawaiian / Pacific Islander ~0.7M, Sikh ~0.5M, then Other). Sources: 2020 Census for race and Hispanic origin; Pew Research Center and the Arab American Institute for faith and Arab groups, which are rough estimates. Population sets the order only; counts are never divided by it. The family table below is kept for background.

You suggested splitting Asian into finer groups (Indian, Sikh, Southeast Asian, East Asian, West Asian and Middle Eastern). Here is what the authoritative data can and can't support:

- **The FBI does not split "Anti-Asian".** There is no anti-Chinese, anti-Indian or anti-Vietnamese code, so a police-reported, national split of East, Southeast and South Asian **does not exist**. Faking one, for example by apportioning Asian incidents by census population, would invent numbers, so we don't.
- **The FBI does record faith-based bias** for communities that are mostly South Asian, Middle Eastern or Jewish. Sikh, Hindu and Muslim Americans are often targeted for perceived race or ethnicity, not doctrine; the 2001 attacks on Sikh men "mistaken for Muslims" are the classic example. So we keep these as **ethno-religious groups** and place them under their regional family. That gets as close to the finer split as the official data allows.

| Family | Group | FBI bias code(s) | Available | Notes |
|---|---|---|---|---|
| Black | Black / African American | Anti-Black or African American | 1991– | Largest group every year |
| White | White | Anti-White | 1991– | |
| Hispanic / Latino | Hispanic / Latino | Anti-Hispanic or Latino | 1991– | |
| **Asian & South Asian** | Asian (East, Southeast & South) | Anti-Asian | 1991– | FBI does not split this further |
| | Sikh | Anti-Sikh | **2015–** | Mostly Punjabi / South Asian. Kept separate as you suggested, because the community is so distinctly targeted. |
| | Hindu | Anti-Hindu | **2015–** | Mostly South Asian |
| | Buddhist | Anti-Buddhist | **2015–** | Mostly East / Southeast Asian |
| **Middle East & West Asia** | Arab | Anti-Arab | 1991–2003, **2015–** | Folded into "Other ethnicity" 2004–2014. The chart shows a gap, not zeros. |
| | Muslim | Anti-Islamic (Muslim) | 1991– | Ethno-religious. Spans Arab, South Asian, Black and other Muslims. |
| **Jewish** | Jewish | Anti-Jewish | 1991– | Ethno-religious. Second-largest group overall. |
| **Indigenous** | American Indian / Alaska Native | Anti-American Indian or Alaska Native | 1991– | |
| | Native Hawaiian / Pacific Islander | Anti-Native Hawaiian or Other Pacific Islander | **2013–** | Counted as "Asian" before 2013 |
| **Other** | Multiple races (group) | Anti-Multiple Races, Group | 1991– | |
| | Other race / ethnicity / ancestry | Anti-Other Race/Ethnicity/Ancestry | 1991– | |

Excluded on purpose, because they aren't race or ethnicity: sexual orientation, gender, gender identity, disability, and Christian, atheist and other-religion biases. Of the 277,135 incidents, **215,530** have at least one bias in the table above.

The page shows a "since" badge on groups whose code starts after 1991, so a line beginning in 2015 isn't misread as "no crimes before 2015".

## 2. Crime type

The FBI uses about 50 NIBRS offense names. We collapse them into **10 categories in 3 families**. The splits keep the distinctions people care about (threat vs. injury vs. death; people vs. property):

| Family | Category | FBI offenses | Share of incidents* |
|---|---|---|---|
| Against people | Intimidation | Intimidation (threats, no physical attack) | ~31% |
| | Simple assault | Simple Assault | ~20% |
| | Aggravated assault | Aggravated Assault (weapon or serious injury) | ~12% |
| | Murder & manslaughter | Murder and Nonnegligent Manslaughter, Negligent Manslaughter | <0.2% |
| | Sexual violence | Rape, Sodomy, Sexual Assault With An Object, Criminal Sexual Contact, Statutory Rape, Incest | <0.5% |
| | Robbery | Robbery | ~2% |
| Against property | Vandalism & property damage | Destruction/Damage/Vandalism of Property | ~31% |
| | Arson | Arson | <1% |
| | Burglary & theft | Burglary, all larceny and theft types, Motor Vehicle Theft, Stolen Property | ~4% |
| Other | Other offenses | Drugs, weapons, fraud, kidnapping, trafficking, "Not Specified", … | ~1.5% |

\*Shares across all hate crime incidents; they add to more than 100% because some incidents include several offenses.

Murder and sexual violence are tiny in count but kept separate because they matter. The page uses a log or zoom option so they stay readable.

## 3. Offender race ("assailant")

FBI `offender_race`, which describes the offender(s) in the incident as recorded by police:

White · Black / African American · Asian · American Indian / Alaska Native · Native Hawaiian / Pacific Islander · Multiple races · **Unknown / not recorded** (FBI "Unknown" plus "Not Specified", about 44% of incidents).

The list is ranked by approximate US population (2020 Census): White, Black, Multiple, Asian, American Indian / Alaska Native, Native Hawaiian / Pacific Islander, then Unknown.

**Why there's no "Hispanic" offender race:** the FBI, like the Census, treats Hispanic / Latino as an *ethnicity*, recorded in a separate `offender_ethnicity` field. That field is empty before 2013, sparse until 2016, and still "Not Specified" or "Unknown" for most incidents. The site offers it as its own **Ethnicity** section in the Offender filter (Hispanic / Latino, Not Hispanic / Latino, Mixed group, Not recorded), so picking Hispanic only counts incidents where ethnicity was recorded.

## 4. Time

Year (1991–2025) is the main axis. Month is kept in the data so the page can zoom into short spikes such as March 2020 (COVID) and October 2023.
