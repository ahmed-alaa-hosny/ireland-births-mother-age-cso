# Ireland births by age of mother, 2008 to 2024

![chart](births_mother_age_chart.png)

**Independent learning exercise** on public data (CSO PxStat table VSA15, births by region and age of mother; VSA01 for a cross-check). Not employer work, no personal data.

## Question
Births in Ireland fell by about 22,000 a year between 2008 and 2024. Which mothers does the fall come from?

## Findings
- Births per year: 75,173 (2008) to 53,189 (2024), a fall of 21,984.
- Births to mothers under 35: 54,992 to 31,895, **a fall of 23,097**. Births to mothers aged 35 and over: 20,156 to 21,294, a rise of 1,138.
- So the whole fall, and a little more, is among mothers under 35. The share of births to mothers 35 and over went from 26.8% to 40.0%.
- The 35+ share peaked at 40.8% in 2021 and has stayed near 40% since 2019. Mothers aged 40 to 44 went from 4.1% to 8.2% of births.
- Under-20 mothers went from 3.2% to 1.2% of births.

## Validation
- For all 153 year-and-region cells, the age groups add up exactly to the "All ages" row (the script asserts this).
- Totals against CSO VSA01 (births by occurrence, both sexes): identical in 12 of the 17 years. They differ in 2013 (-24), 2015 (+373), 2017 (-6) and 2020 (+853). I did not find the reason in the table notes, probably a registration versus occurrence difference. The differences are under 2% of births and do not change the findings.

## Limits
- These are counts of births, not birth rates. The number of women in each age group changed over the period, which the data here does not adjust for. Do not read it as "women under 35 are choosing fewer children".
- "Outside the State" is included in the totals (small).
- The data does not say why. No causal claim.

## Files
`births_mother_age.py` (downloads the tables and rebuilds everything), `births_mother_age.csv`, chart, `theme.py`.
