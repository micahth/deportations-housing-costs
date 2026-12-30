# Do More Deportations Mean Cheaper Housing?

"Want cheaper rent?" U.S. Immigration and Customs Enforcement (ICE) asked in a December 23, 2026 post on X. "Deport the illegal aliens Americans are competing against in the housing market" (U.S. Immigration and Customs Enforcement [@ICEgov], 2026b).

The evidence cited was a *Wall Street Journal* article from the same day, which reported that rents fell 30% at one San Antonio apartment complex and 20% at one complex outside Atlanta, along with statements from landlords and lenders saying that immigration enforcement had led to more vacancies and lower rents (Picciotto, 2026).

Whereas ICE saw this as a good thing, the *Wall Street Journal* article focused on how this decline harms landlords, but they both said that greater deportations were dampening housing costs, at least in some places. Is this actually the case?

On the surface, it makes sense that decreased demand would have a dampening impact on housing costs, and lower housing costs has been something the Trump Administration and others with similar positions have claimed would stem from increased deportations (Mudd, 2026; U.S. Department of Homeland Security, 2026; Vance, 2025; Vance & Walz, 2024; The White House, 2026). But conclusions that hold in a simple model do not always carry over to the actual economy (Pfleiderer, 2018).

This project looks at 366 metro areas to determine how increased deportations, as well as people voluntarily leaving the U.S. after being arrested by ICE, are associated with housing costs. The [report](final_report.md) has the full write-up and references.

## So what?

**Rents did rise more slowly in metros where more people were removed or left. But the gap was larger before the crackdown began, and it mostly disappears once new construction and other differences between metros are taken into account. Large metros are the exception, and the evidence there is not settled.**

| Rent growth | Fifth with the fewest departures | Fifth with the most departures |
|---|---:|---:|
| Year to August 2024 (before) | 4.7% | 2.7% |
| Year to August 2026 | 3.9% | 2.5% |

![Departure rates and rent changes, and the same gap by year](figures/departures_and_rents.png)

## Two Models

Change in rent growth, in points, per doubling of each rate [95% interval], 366 metros:

| | Income change and population | Adding new construction | Full controls |
|---|---:|---:|---:|
| **Model 1:** all departures | -0.21 [-0.37, -0.04] | -0.07 [-0.23, 0.08] | -0.02 [-0.22, 0.18] |
| **Model 2:** formal removals | 0.14 [-0.12, 0.40] | 0.12 [-0.05, 0.30] | 0.12 [-0.13, 0.37] |
| **Model 2:** voluntary departures | -0.31 [-0.50, -0.11] | -0.18 [-0.34, -0.02] | -0.14 [-0.31, 0.03] |

1. **Rents rarely fell.** From August 2025 to August 2026 they fell in 17 of 366 metros, including 7 of the 73 with the highest departure rates.
2. **The link is older than the crackdown.** The first version of Model 1 gives -0.26 for the year ending August 2024 and -0.21 for the year ending August 2026. The difference is 0.06 [-0.16, 0.25].
3. **The whole crackdown looks the same.** Counting departures from January 20, 2025 and rent growth from August 2024 gives -0.02 [-0.25, 0.22] with full controls.
4. **Removals show no link to slower rent growth.** Voluntary departures do until the full controls are added (p = .105), but the two rates are highly correlated (0.83) and hard to separate.
5. **Large metros are less settled.** Weighted by population, Model 1 still gives -0.37 [-0.61, -0.14] with full controls. It stays below zero whichever large metro is left out, though it falls to -0.20 [-0.31, -0.09] without San Francisco.
6. **A small effect cannot be ruled out.** The Dallas Fed's estimate would imply about 0.12 points per doubling, which is inside the main interval.

## Methods

| | |
|---|---|
| **Unit** | 366 U.S. metropolitan areas with rent and home value data, July 2023 definitions (Office of Management and Budget, 2023) |
| **Departures** | People in ICE's arrest records (U.S. Immigration and Customs Enforcement, 2026a) who left from August 2025 through July 2026, whenever they were arrested, per 100,000 residents of the metro of arrest, on a log2 scale. 0.5 is added to each count because nine metros had no voluntary departures. Repeat records of one person leaving on one date count once (14,182 dropped), and 963 with a departure dated before the arrest are dropped |
| **Formal removals** | Case status 6 (deported/removed) or 8 (excluded/removed) |
| **Voluntary departures** | Case status 3 (voluntary departure confirmed), 9 (voluntary return witnessed) or 0 (withdrawal permitted) |
| **Income change** | Growth in median household income from 2023 to 2024 (U.S. Census Bureau, n.d.-e, n.d.-f), in log points x 100, not adjusted for inflation. The figure and the by-year results before 2024 use personal income per resident (U.S. Bureau of Economic Analysis, 2026), because the median data on hand begin in 2022 (U.S. Census Bureau, n.d.-d). `by_year.csv` has both measures for 2024 to 2026 |
| **Population** | Log of 2020-2024 average population (U.S. Census Bureau, n.d.-b). This is a level and not growth |
| **Housing costs** | August-to-August change in Zillow's rent index (Zillow, 2026b) and home value index (Zillow, 2026a), in log points x 100 |
| **Full controls** | Income change, population, all and multifamily homes permitted per 1,000 residents in 2021-2024 (U.S. Census Bureau, n.d.-c), growth in the year to August 2024, non-citizen share, home value growth from February 2020 to June 2022, and Census region. All were measured before 2025 |
| **Uncertainty** | 95% intervals, clustered by state (51 groups, including D.C.). The before-and-after differences resample whole states 1,999 times |

**Why 366 metros and not 387.** `data/metro_panel.csv` has a row for each of the 387 metros in the July 2023 definitions. The models leave out 21 of them:

- **Rent data that start too late (12).** The models need rent growth from August 2023, and Zillow's rent index begins after that for Beckley, WV; Dalton, GA; Eagle Pass, TX; Elmira, NY; Gadsden, AL; Glens Falls, NY; Grand Island, NE; Lewiston, ID-WA; Lima, OH; Paducah, KY-IL; Sandusky, OH; and Vineland, NJ.
- **No home values in the Zillow copy used here (3).** Dayton-Kettering-Beavercreek, OH; Kiryas Joel-Poughkeepsie-Newburgh, NY; and Prescott Valley-Prescott, AZ.
- **In neither Zillow file (4).** Amherst Town-Northampton, MA; Kenosha, WI; Slidell-Mandeville-Covington, LA; and Waterbury-Shelton, CT.
- **No ICE arrests from August 2025 through July 2026 (1).** Watertown-Fort Drum, NY.
- **Missed by the name matching (1).** Lexington Park, MD has complete data, but Zillow lists it as "California, MD" and the code does not connect the two. Adding it changes the Model 1 rent estimates by about 0.01. In Model 2, the voluntary departures estimate with new construction goes from -0.18 [-0.34, -0.02] to -0.14 [-0.31, 0.04], and so it is no longer statistically significant.

By-year comparisons leave out earlier growth and the 2020-22 boom, because those overlap with the years being tested. The models were changed after earlier results were known, and so this is exploratory. The first version used arrests, and a later one used the 2024 to 2025 income change, which could itself have been affected by the crackdown. Both are kept as robustness checks.

**Caveats.** These are associations, not proof of cause. The records cover only people ICE arrested, and not people who left on their own. The place of arrest is not necessarily where someone lived, and 7.2% of departures had no metro or micro area. One-year changes in median income are noisy: 154 of 366 exceed their margin of error. Three other income measures, including the 2024 to 2025 change (U.S. Census Bureau, n.d.-f, n.d.-g) and five-year medians (U.S. Census Bureau, n.d.-a), are used as checks, and the results for departures are nearly the same with each. Median comparisons for the year ending August 2024 leave out Cleveland and Wildwood-The Villages, which had different codes in 2022. Per-resident comparisons for the year ending August 2025 leave out four Connecticut metros because BEA changed their boundaries. Zillow measures asking rents, not what current tenants pay, and its metro boundaries can differ slightly from the 2023 definitions.

## Reproduce

```bash
python -m pip install -r requirements.txt
python analysis/housing_costs.py              # results and figure from the committed metro table
python analysis/housing_costs.py --download   # rebuild the metro table from pinned, checksummed sources
```

| File | Contents |
|---|---|
| `final_report.md` | The report, with references |
| `data/metro_panel.csv` | One row per metro |
| `data/census_median_income.csv` | Median household income and margins of error by metro, 2022-2025 |
| `data/bea_county_income.csv` | County personal income and population, 2016-2025, trimmed from BEA's CAINC1 file |
| `results/main_models.csv` | Every coefficient in both models, for rents and home values |
| `results/by_year.csv` | Both models for each year ending August 2018 to 2026 |
| `results/robustness.csv` | Robustness checks, including the whole crackdown and state fixed effects |
| `results/placebo_difference.csv` | Year to August 2026 minus year to August 2024, with intervals |
| `results/joint_tests.csv` | Model 2: joint tests and the two estimates combined |
| `results/leave_one_out.csv` | The population-weighted estimate without each metro of 500,000 or more |
| `results/departure_rate_fifths.csv` | Metros grouped by departure rate |

## Data Sources

The Zillow and OMB files, the building permits and the five-year Census estimates come from other people's GitHub copies, pinned to a commit with a checksum in `analysis/housing_costs.py`. The one-year Census medians and the BEA file were downloaded from the publishers. The ICE records come from the Deportation Data Project's own GitHub account.

### Checking the GitHub copies

The copies were checked on December 29, 2026. No errors were found, but most of these are partial checks and not full file comparisons.

| Copy | Checked against | Result |
|---|---|---|
| Zillow rents | Zillow's August 2026 market report (Zillow, 2026c) | Rent levels match to the dollar for the U.S. and all 50 metros in the report, and yearly changes match to the rounding |
| Zillow home values | The same report, and a separately downloaded copy for 61 metros | Growth is identical to the separate copy. It differs from the August report by up to 1.0 point (correlation 0.99), as this is a later release and Zillow revises its history |
| Building permits | The Census Bureau's own files for 2021-2024 | All four files are exactly the same size, and every county spot-checked matches |
| Five-year population, 2015-2019 and 2020-2024 | Published U.S. totals (American Redistricting Project, n.d.; Maryland Department of Planning, n.d.) | Both totals match exactly. Two separate 2020-2024 copies also agree for all 3,144 counties |
| Non-citizen share, 2020-2024 | Published U.S. total (Maryland Department of Planning, n.d.) | The counties add up to 22,675,208, against a published 22,674,672. The gap comes from rounded percentages |
| Five-year median income | County figures reported elsewhere | Two 2020-2024 county figures match. The 2015-2019 medians were not checked directly. They are used in one robustness check only |
| Metro definitions | Census Bureau metro names and codes, and the Deportation Data Project's county crosswalk | All 536 names match, and all 1,789 counties in the crosswalk fall in the same metro |

## References

American Redistricting Project. (n.d.). *Total non-citizen population*. Retrieved December 29, 2026, from https://thearp.org/blog/apportionment/2020-citizen/

Maryland Department of Planning. (n.d.). *Selected social characteristics: United States, 2020-2024 American Community Survey 5-year estimates*. Retrieved December 29, 2026, from https://planning.maryland.gov/MSDC/SiteAssets/ACS_Tables/5-Year/2020-2024/Reports/US_ACS_2020-2024.aspx

Mudd, B. (2026, October 1). Fighting inflation through deportations - Top 3 takeaways, October 1st, 2026. WJNO. https://wjno.iheart.com/featured/brian-mudd/content/2026-10-01-fighting-inflation-through-deportations-top-3-takeaways-october-1st-2026/

Office of Management and Budget. (2023). *Core based statistical areas (CBSAs), metropolitan divisions, and combined statistical areas (CSAs), July 2023* [Data set]. Retrieved December 24, 2026, from https://github.com/jenniferpeebles/omb_msas_historical_delineation

Pfleiderer, P. (2018). Chameleons: The Misuse of Theoretical Models in Finance and Economics. Economica (London). https://doi.org/10.2139/ssrn.2414731

Picciotto, R. (2026, December 23). 'A road to foreclosure': How the immigration crackdown is sinking landlords. *The Wall Street Journal*. https://www.wsj.com/real-estate/a-road-to-foreclosure-how-the-immigration-crackdown-is-sinking-landlords-17c176a2

U.S. Bureau of Economic Analysis. (2026, December 2). *CAINC1: County personal income summary: Personal income, population, per capita personal income* [Data set]. https://apps.bea.gov/regional/zip/CAINC1.zip

U.S. Census Bureau. (n.d.-a). *American Community Survey, ACS 5-year estimates detailed tables, Table B19013, 2015-2019 and 2020-2024* [Data set]. Retrieved December 29, 2026, from https://github.com/1iiiiii/Housing-Affordability-Map

U.S. Census Bureau. (n.d.-b). *American Community Survey, ACS 5-year estimates data profiles, 2020-2024* [Data set]. Retrieved December 24, 2026, from https://github.com/coreysparks/county_race_ethnicity

U.S. Census Bureau. (n.d.-c). *Building Permits Survey: Annual county files, 2021-2024* [Data set]. Retrieved December 24, 2026, from https://github.com/emmamurphy13/Assignment2_Advanced_Data

U.S. Census Bureau. (n.d.-d). *Median Household Income in the Past 12 Months (in 2022 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2022.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-e). *Median Household Income in the Past 12 Months (in 2023 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2023.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-f). *Median Household Income in the Past 12 Months (in 2024 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2024.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-g). *Median Household Income in the Past 12 Months (in 2025 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2025.B19013?g=010XX00US$3100000

U.S. Department of Homeland Security [@DHSgov]. (2026, September 25). DHS is reducing your rent, especially in states that cooperate with @ICEgov. Texas accounted for about a quarter of ICE [Post]. X. https://x.com/DHSgov/status/2103480094480122350

U.S. Immigration and Customs Enforcement. (2026a). *ICE arrests* (Commit 539c44a) [Data set]. Deportation Data Project. Retrieved December 24, 2026, from https://github.com/deportationdata/ice

U.S. Immigration and Customs Enforcement [@ICEgov]. (2026b, December 23). *Want cheaper rent? Deport the illegal aliens Americans are competing against in the housing market. Following ICE enforcement operations, rental* [Link attached] [Post]. X. https://x.com/ICEgov/status/2135816132527632692

Vance, J. D. (2025, March 10). Remarks by the Vice President at the National League of Cities Conference [Speech transcript]. The American Presidency Project. https://www.presidency.ucsb.edu/documents/remarks-the-vice-president-the-national-league-cities-conference-0

Vance, J. D., & Walz, T. (2024, October 1). Vice presidential debate in New York City [Debate transcript]. The American Presidency Project. https://www.presidency.ucsb.edu/documents/vice-presidential-debate-new-york-city

The White House. (2026, January 14). Mass deportations are improving Americans' quality of life. https://www.whitehouse.gov/releases/2026/01/mass-deportations-are-improving-americans-quality-of-life

Zillow. (2026a). *Zillow Home Value Index (ZHVI): Metro and U.S.* [Data set]. Retrieved December 24, 2026, from https://github.com/anaisbenamor/Capstone-Project---Zillow-Offers---Anais-Ben-Amor

Zillow. (2026b). *Zillow Observed Rent Index (ZORI): Metro and U.S.* [Data set]. Retrieved December 24, 2026, from https://github.com/jk98190/Zillow

Zillow. (2026c, September). *Elevated rates slow home sales as buyer demand softens (Zillow August market report)*. https://www.zillow.com/research/august-2026-market-report/

I wrote most of the code, README, and report myself. I used Claude to review the project, and I am responsible for the final analysis and text.
