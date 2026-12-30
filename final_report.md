# Do More Deportations Mean Cheaper Housing?

Micah Holmquist | December 30, 2026

## So what?

On December 23, 2026, U.S. Immigration and Customs Enforcement (ICE) made a simple offer on X: "Lower Rent. Support Mass Deportations" (U.S. Immigration and Customs Enforcement [@ICEgov], 2026b). If that is how housing markets work, then rents should have fallen, or at least grown more slowly, where the most people were removed or left per resident. This report looks at whether they did in 366 U.S. metro areas.

Rents did grow more slowly in those places. In the year to August 2026 they rose 2.5% in the fifth of metros with the most departures and 3.9% in the fifth with the fewest. But in the year to August 2024, before the crackdown began, the same two groups were at 2.7% and 4.7%. The gap was larger before the crackdown than during it.

The link between departures and rent growth also largely disappears once new construction and other differences between the metro areas are taken into account. There is one important exception. When large metros are given more weight, a link remains, and it is not settled whether that link is new. An effect across a whole metro of anything like the 20% or 30% that ICE cites is not in these data, but a smaller one could be happening.

## The Claim

The ICE post linked to a *Wall Street Journal* article by Rebecca Picciotto, "'A Road to Foreclosure': How the Immigration Crackdown Is Sinking Landlords" (Picciotto, 2026b). ICE took two figures from it: rents "DROPPED 30%" at one San Antonio complex, and "DROPPED 20%" in "certain areas" of the Atlanta suburbs.

The first figure is described accurately. Rent at a 300-unit San Antonio complex went from $1,000 a month to $700 after agents arrested three tenants and more than a dozen others left. The second is less so. The "certain areas" are a single 260-unit community in one Atlanta suburb, where rents are 20% lower and 10% of the units are still vacant (Picciotto, 2026b).

The article also contains several things that ICE's post does not mention (Picciotto, 2026b):

- **The discounts may not last.** Price relief of this kind typically lasts from several months to a year, and landlords quoted in the article expect rents to go back up.
- **The cheaper units are often in bad shape.** Owners who lose rental income put off repairs, and so the lower rents are not attracting many new tenants.
- **San Antonio already had a glut.** Developers overbuilt there during the pandemic, as they did in many Sunbelt cities.
- **Some of the demand moved.** Some immigrants have left targeted complexes for the suburbs, where one owner of San Antonio rentals says occupancy "has never been better."

That said, the article does not support dismissing the effect of enforcement either. Landlords and lenders in seven metros tie falling occupancy to raids, and the co-CEO of a firm with raided properties in Dallas blames demand and specifically not supply. Loan servicers have cited immigration enforcement as a possible reason for distress on at least 53 apartment loans in the past 12 months.

This emphasis on deportations leading to lower housing costs is not new, but rather has been a consistent part of the Trump Administration's rhetoric (Carbonaro, 2026; Picciotto, 2026a). In early 2026 the Department of Homeland Security posted "Want affordable housing? Help report illegal aliens in your area," and the White House cited deportations as the reason that home listing prices were falling in cities such as Austin, San Diego and San Jose. Economists and housing analysts, in contrast, mostly pointed to oversupply and to fewer people moving to those places from other states (Picciotto, 2026a). In September 2026 the Department of Homeland Security credited deportations for falling rents in San Antonio, Austin, Atlanta and several other metros, although construction had been pushing rents down in many of those places for some time (Carbonaro, 2026).

None of this makes the underlying idea foolish. Fewer renters should mean lower rents, all else being equal, and a Dallas Fed working paper finds that unauthorized immigration did raise rents and home prices (Wilson & Zhou, 2026). The question here is a narrower one: did housing costs behave differently where there were more departures?

## How Large an Effect Should One Expect?

In the typical metro in the top fifth, 193 people per 100,000 residents were removed or left over the year. That is about 0.2% of the population.

The Dallas Fed paper mentioned above estimates that unauthorized immigrant workers equal to 1% of a metro's initial employment raised rents by about 1.4% (Wilson & Zhou, 2026). Suppose that this works the same way in reverse, that everyone who left was working, and that about half of all residents have jobs. These are generous assumptions, as many of the people who left were presumably not leaseholders, or came from households that stayed. Rents in the top fifth would then have grown about 0.5 points less than rents in the bottom fifth, or roughly 0.12 points less for each doubling of the departure rate.

By the same math, a 20% drop in rents across a metro would require about 7% of its residents to leave. That is roughly 36 times what the typical metro in the top fifth saw. Consequently it is to be expected that there would no dramatic impact given the actual numbers.
 
## The Two Models

Both models are multivariable linear regressions (ordinary least squares) with 366 metros. The outcome is the change in rent, or in home values, from August 2025 to August 2026, in log points times 100, which is close to a percentage change.

- **Model 1** treats everyone who left as one group: formal removals and voluntary departures added together.
- **Model 2** enters formal removals and voluntary departures as two separate variables.

**Who is counted.** The counts come from ICE's own arrest records, which note when and how a person left the country (U.S. Immigration and Customs Enforcement, 2026a). People are counted by the date they *left*, from August 2025 through July 2026, no matter when they were arrested. About 37,000 of them were arrested before August 2025. This matters because removals take somewhat longer than voluntary departures (a median of 22 days after arrest, compared with 15). Following a group of recent arrests instead would have undercounted removals.

There were 200,989 formal removals and 125,378 voluntary departures. That leaves out 14,182 repeat records of the same person leaving on the same date and 963 records with a departure dated before the arrest. Someone who left on two different dates is counted twice, which applies to about 3,300 people. Each person is placed in the metro where they were arrested, and 274,390 of the 326,367 departures could be placed in one of the 366 metros (Office of Management and Budget, 2023). "Voluntary" is ICE's term. Everyone in these records had been arrested first, and people who left without ever being arrested are not in them.

**The departure rate.** The rate is the number of departures per 100,000 residents, on a log base 2 scale, so that each estimate is the difference that goes with a doubling. Because nine metros had no voluntary departures, 0.5 was added to every count. Doublings mean less when the counts are tiny, and so the models were also run without the 19 metros that had fewer than 10 departures.

**The controls.** They are added in three steps:

| Step | Variables | Measured |
|---|---|---|
| Income change and population | Change in median household income (U.S. Census Bureau, n.d.-e, n.d.-f) | 2023 to 2024 |
| | Log of population, the level and not its growth (U.S. Census Bureau, n.d.-b) | 2020-2024 average |
| Adding new construction | All homes, and multifamily homes, permitted per 1,000 residents (U.S. Census Bureau, n.d.-c) | 2021-2024 |
| Full controls | Rent (or home value) growth in an earlier year (Zillow, 2026a, 2026b) | August 2023 to August 2024 |
| | Pandemic home value growth (Zillow, 2026a) | February 2020 to June 2022 |
| | Non-citizen share of residents (U.S. Census Bureau, n.d.-b) | 2020-2024 average |
| | Census region | Fixed |

Every one of these was measured before 2025, and so none of them could have been changed by the crackdown. An earlier draft used the income change from 2024 to 2025, which could have been. All 366 metros have the income figures. Brackets show 95% confidence intervals, with standard errors clustered by state, since enforcement and housing markets both vary by state.

**The dates.** ICE's claim is from December, but the records end on August 6, 2026, and so July and August are where the comparison has to stop. The crackdown also began in January 2025, seven months before the main window opens. A second version, reported below, covers the whole period.

## What the Data Show

**Rents rarely fell anywhere.** Between August 2025 and August 2026 they fell in 17 of the 366 metros. Amongst the 73 metros with the highest departure rates, they fell in 7 and rose in the other 66.

| Fifth of metros by departure rate | Median departures per 100,000 | Rent change, year to Aug 2026 | Rent change, year to Aug 2024 | Metros where rent fell | Home value change, year to Aug 2026 |
|---|---:|---:|---:|---:|---:|
| 1 (lowest) | 9 | 3.9% | 4.7% | 1 of 74 | 3.1% |
| 2 | 25 | 3.2% | 4.7% | 3 of 73 | 2.5% |
| 3 | 50 | 3.4% | 4.0% | 2 of 73 | 1.9% |
| 4 | 86 | 2.8% | 3.6% | 4 of 73 | 1.7% |
| 5 (highest) | 193 | 2.5% | 2.7% | 7 of 73 | 1.0% |

*Note.* *Note.* Data are from U.S. Immigration and Customs Enforcement (2026a), U.S. Census Bureau (n.d.-b), and Zillow (2026a, 2026b), U.S. Census Bureau (n.d.-b), and Zillow (2026a, 2026b).

### Model 1: All Departures Together

| Estimated effect on rent growth (points) | Income change and population | Adding new construction | Full controls |
|---|---:|---:|---:|
| Departures, per doubling of the rate | -0.21 [-0.37, -0.04] | -0.07 [-0.23, 0.08] | -0.02 [-0.22, 0.18] |
| Income change, per 1% | -0.02 [-0.05, 0.02] | -0.01 [-0.05, 0.02] | -0.02 [-0.05, 0.01] |
| Metros | 366 | 366 | 366 |
| R² | 0.05 | 0.13 | 0.20 |

With only income change and population in the model, each doubling of the departure rate goes with 0.21 percentage points less rent growth. That falls by more than half when permits are added, and is close to zero with full controls.

This is consistent with construction accounting for much of the gap, but it does not prove it. The top fifth of metros permitted 28.3 homes per 1,000 residents from 2021 through 2024, compared with 12.2 in the bottom fifth. Permits could also be standing in for the larger Sunbelt boom and bust, or for rents settling down after the pandemic. And a permit is not a finished building. Completions or vacancy rates would be a sharper test.

Home values tell much the same story: -0.35 [-0.65, -0.04] with income change and population, -0.13 [-0.37, 0.10] with construction and 0.05 [-0.10, 0.20] with full controls.

### Was the Gap There Before?

The first version of Model 1 was also run on the year ending August 2024, using the income change from 2022 to 2023 (U.S. Census Bureau, n.d.-d, n.d.-e). Departures that had not happened yet cannot explain rent growth in that year. The estimate is nonetheless -0.26, compared with -0.21 for the year ending August 2026 in the same 364 metros. The difference between the two is 0.06 points [-0.16, 0.25], with an interval that comes from resampling whole states.

So there is no sign that the gap grew once the crackdown began. That said, the interval is wide enough that a modest change in either direction cannot be ruled out.

![Departure rates and rent changes, and the same gap by year](figures/departures_and_rents.png)

*Note.* The lower panel uses income per person (U.S. Bureau of Economic Analysis, 2026) so that all five years can be measured the same way.

The gap is not a permanent feature of these metros, though. It does not appear in the years ending August 2022 and August 2023, and so something seems to have changed at least a year before the crackdown.

### The Whole Crackdown

The main window leaves out departures from the first seven months of the crackdown. The second version counts everyone who left from January 20, 2025 through July 2026 (417,688 people) and looks at rent growth over two years, from August 2024 to August 2026.

| Estimated effect over two years (points) | Income change and population | Adding new construction | Full controls |
|---|---:|---:|---:|
| Rent, per doubling of all departures | -0.48 [-0.84, -0.12] | -0.14 [-0.37, 0.10] | -0.02 [-0.25, 0.22] |
| Home values, per doubling of all departures | -0.78 [-1.50, -0.05] | -0.25 [-0.78, 0.28] | 0.35 [0.09, 0.61] |

The pattern for rents is the same. Metros with many departures early on also had many later (the two rates correlate at 0.99), and so the longer window mostly ranks the metros the same way. With full controls, home values actually grew *more* where there were more departures. I would not read much into that, but it is the opposite of what ICE's claim would predict. Records from before August 2025 are also weaker, as only 79% of those departures can be tied to a metro or micro area.

### Model 2: Removals and Voluntary Departures Separately

| Estimated effect on rent growth (points) | Income change and population | Adding new construction | Full controls |
|---|---:|---:|---:|
| Formal removals, per doubling | 0.14 [-0.12, 0.40] | 0.12 [-0.05, 0.30] | 0.12 [-0.13, 0.37] |
| Voluntary departures, per doubling | -0.31 [-0.50, -0.11] | -0.18 [-0.34, -0.02] | -0.14 [-0.31, 0.03] |
| Both together, per doubling of each | -0.17 [-0.34, 0.00] | -0.06 [-0.21, 0.10] | -0.02 [-0.23, 0.20] |
| Joint test that both are zero | p = .003 | p = .083 | p = .263 |
| Metros | 366 | 366 | 366 |
| R² | 0.07 | 0.14 | 0.21 |

Formal removals have no clear link to rent growth in any version. The slower rent growth goes along with voluntary departures, and that link survives adding construction. With full controls it is no longer statistically significant (p = .105).

There are four reasons not to make too much of the split:

- **The two rates move together.** They correlate at 0.83, and so the model has a hard time telling them apart. Doubling both gives -0.02 with full controls, the same as Model 1. In other words, the model is dividing a total of nearly zero between two variables that look alike.
- **The estimate is large for the number of people involved.** The arithmetic above would predict about 0.04 points per doubling for voluntary departures. The estimate is more than three times that.
- **It looks similar before the crackdown.** The estimate for the year ending August 2024 is -0.31 [-0.63, 0.01]. That is a similar size but is imprecise, and so it neither clears voluntary departures nor convicts them. The difference between the two years is 0.00 [-0.28, 0.31].
- **The dates are not quite the dates that matter.** A person leaves their housing when they are arrested, not when they leave the country, and that gap is somewhat longer for removals.

## San Antonio and Atlanta

San Antonio had 319 departures per 100,000 residents, the 14th highest rate of the 366 metros and well within the top fifth. Rents there fell 1.3% in the year to August 2026. But they had also fallen in each of the three years before that: by 0.8% in the year to August 2023, 0.4% in the year to August 2024 and 1.4% in the year to August 2025.

Atlanta had 113 departures per 100,000, which ranks 78th and puts it in the second-highest fifth. Rents there rose 2.0%.

To put it another way, what happened at one complex is not what happened across the metro. A renter who moved into the San Antonio complex could be saving $300 a month, and that is real money. But the complex is also about 20% empty (Picciotto, 2026b), and so there does not seem to be a rush to take the offer.

## Where This Could Be Wrong

**Large metros.** This is the strongest evidence in ICE's favor. The main models ask about the average metro. Weighting by population asks instead about the metro where the average person lives, and there Model 1 still finds a link with full controls: -0.37 points per doubling [-0.61, -0.14]. Amongst the 107 metros with at least 500,000 residents, without weights, the estimate is -0.37 [-0.73, 0.00], which is just barely statistically significant (p = .048).

Each of those 107 metros was then left out in turn. The weighted estimate stays between -0.32 and -0.40 for all but one. Without San Francisco, where rents jumped 10.3% and the departure rate was low, it is -0.20 [-0.31, -0.09]. So one metro accounts for close to half of the estimate, but not all of it.

A weighted link was also there before the crackdown. In a version of the model that can be run for both years, it was -0.18 in the year to August 2024 and -0.40 in the year to August 2026. That looks like growth, but the difference is not statistically significant (-0.22 [-0.46, 0.21]). There is no similar link for home values, where the weighted estimate is -0.03 [-0.17, 0.11].

**Small effects.** The typical metro in the top fifth had a little over four more doublings of the departure rate than the typical metro in the bottom fifth. The main interval for Model 1 therefore leaves room for a difference of up to roughly 1.0 point less rent growth, or 0.8 points more. The 0.5 points suggested by the Dallas Fed estimate sits comfortably inside that range. This analysis can rule out a large effect across metros. It cannot tell a small one from none. One estimate from the Economic Security Project put the savings to renters at about $4.39 a month (Picciotto, 2026a), which is roughly 0.2% of the typical U.S. asking rent in August 2026 (Zillow, 2026b), and that would be missed as well.

**Comparisons within states.** Comparing metros only with others in the same state gives 0.03 [-0.27, 0.33] for Model 1. In Model 2 it pulls the two estimates further apart: 0.27 [0.01, 0.54] for removals and -0.23 [-0.47, 0.01] for voluntary departures, with a combined estimate of 0.04 [-0.28, 0.36]. Leaving out the metros with fewer than 10 departures gives 0.03 [-0.20, 0.25] for Model 1.

**Single buildings and neighborhoods.** A raid could empty a complex and push down its rent without moving the metro average, and the *Journal* describes exactly that. If the renters who leave then drive up demand in the suburbs of the same metro, the two could even cancel each other out. These data can neither confirm nor rule that out.

**National effects.** This report compares metros with each other. If less immigration slowed rents everywhere at once, it would not show up here. This is a real possibility. The *Journal* cites an estimate from Harvard's Joint Center for Housing Studies that lower immigration will mean over 400,000 fewer new renter households a year by 2027 than in 2024 (Picciotto, 2026b). Departures also miss the people who left on their own or never came.

**The records and the choices.** People are counted where they were arrested, which is not necessarily where they lived. Zillow tracks asking rents and not what current tenants pay. The models were also revised after earlier results were known, and so this is an exploratory analysis. The [README](README.md#methods) lists the files behind each result.

## Further Work

It would be interesting to see the same comparison done with rents by neighborhood or, better yet, by building, since that is the level at which the claim is being made. Rents in older, cheaper apartments also deserve a separate look, as those are the buildings the *Journal* describes and where one would expect any effect to be largest. And it would be worth checking whether rents in raided areas and in nearby suburbs moved in opposite directions. Building completions and vacancy rates would be a better measure of supply than permits. The results for large metros are also worth another look once more months of data are available.

## Conclusion

Rents grew more slowly where more people were removed or left, but they did so before the crackdown as well. In the main comparison the gap mostly disappears once construction and other differences between metros are taken into account. The evidence on voluntary departures is suggestive at most. The link in the largest metros is harder to dismiss, although it too was there before the crackdown, and whether it has grown is an open question. A small effect remains possible, and arithmetic suggests that a small one is all that anybody should have expected. Two apartment complexes with lower rents are evidence about two apartment complexes.

## Appendix: Measuring Income

Income change has no statistically significant link to rent growth in either model. There is a good reason for that. Census bases these figures on a one-year survey, and the change from 2023 to 2024 is larger than its margin of error in only 154 of the 366 metros. The differences between metros are therefore partly noise, and a noisy variable will tend to look less important than it is.

So three other measures were tried in Model 1 with full controls:

| Income measure | Income change, per 1% | Departures, per doubling |
|---|---:|---:|
| Median household income, 2023 to 2024 (main) | -0.02 [-0.05, 0.01] | -0.02 [-0.22, 0.18] |
| Median household income, 2024 to 2025 (U.S. Census Bureau, n.d.-f, n.d.-g) | 0.04 [-0.03, 0.11] | -0.03 [-0.21, 0.16] |
| Five-year medians, 2015-2019 to 2020-2024 (U.S. Census Bureau, n.d.-a) | 0.08 [-0.02, 0.18] | -0.02 [-0.21, 0.18] |
| Personal income per resident, 2024 to 2025 (U.S. Bureau of Economic Analysis, 2026) | 0.21 [0.04, 0.39] | -0.02 [-0.22, 0.17] |

The result for departures is nearly the same with all of them. The last measure is not survey-based but is an average, and so it can be pulled up by a small number of people with very high incomes. It and the 2024 to 2025 medians also overlap with the crackdown, which could itself have affected incomes. None of these measures is adjusted for inflation.

## References

Carbonaro, G. (2026, September 27). *DHS says ICE deportations are pushing down rent. Other factors are at play*. Newsweek. https://www.newsweek.com/dhs-says-ice-deportations-are-pushing-down-rent-other-factors-are-at-play-12493918

Office of Management and Budget. (2023). *Core based statistical areas (CBSAs), metropolitan divisions, and combined statistical areas (CSAs), July 2023* [Data set]. Retrieved December 24, 2026, from https://github.com/jenniferpeebles/omb_msas_historical_delineation

Picciotto, R. (2026a, February 3). Do more deportations mean lower housing costs? *The Wall Street Journal*. https://www.wsj.com/politics/policy/do-more-deportations-mean-lower-housing-costs-948a382d

Picciotto, R. (2026b, December 23). 'A road to foreclosure': How the immigration crackdown is sinking landlords. *The Wall Street Journal*. https://www.wsj.com/real-estate/a-road-to-foreclosure-how-the-immigration-crackdown-is-sinking-landlords-17c176a2

U.S. Bureau of Economic Analysis. (2026, December 2). *CAINC1: County personal income summary: Personal income, population, per capita personal income* [Data set]. https://apps.bea.gov/regional/zip/CAINC1.zip

U.S. Census Bureau. (n.d.-a). *American Community Survey, ACS 5-year estimates detailed tables, Table B19013, 2015-2019 and 2020-2024* [Data set]. Retrieved December 29, 2026, from https://github.com/1iiiiii/Housing-Affordability-Map

U.S. Census Bureau. (n.d.-b). *American Community Survey, ACS 5-year estimates data profiles, 2020-2024* [Data set]. Retrieved December 24, 2026, from https://github.com/coreysparks/county_race_ethnicity

U.S. Census Bureau. (n.d.-c). *Building Permits Survey: Annual county files, 2021-2024* [Data set]. Retrieved December 24, 2026, from https://github.com/emmamurphy13/Assignment2_Advanced_Data

U.S. Census Bureau. (n.d.-d). *Median Household Income in the Past 12 Months (in 2022 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2022.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-e). *Median Household Income in the Past 12 Months (in 2023 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2023.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-f). *Median Household Income in the Past 12 Months (in 2024 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2024.B19013?g=010XX00US$3100000

U.S. Census Bureau. (n.d.-g). *Median Household Income in the Past 12 Months (in 2025 Inflation-Adjusted Dollars)*. American Community Survey, ACS 1-Year Estimates Detailed Tables, Table B19013. Retrieved December 29, 2026, from https://data.census.gov/table/ACSDT1Y2025.B19013?g=010XX00US$3100000

U.S. Immigration and Customs Enforcement. (2026a). *ICE arrests* (Commit 539c44a) [Data set]. Deportation Data Project. Retrieved December 24, 2026, from https://github.com/deportationdata/ice

U.S. Immigration and Customs Enforcement [@ICEgov]. (2026b, December 23). *Want cheaper rent? Deport the illegal aliens Americans are competing against in the housing market. Following ICE enforcement operations, rental* [Link attached] [Post]. X. https://x.com/ICEgov/status/2135816132527632692

Wilson, D. J., & Zhou, X. (2026). *The impacts of unauthorized immigration on U.S. labor and housing markets: New evidence from administrative microdata* (Working Paper No. 2607). Federal Reserve Bank of Dallas. https://doi.org/10.24149/wp2607

Zillow. (2026a). *Zillow Home Value Index (ZHVI): Metro and U.S.* [Data set]. Retrieved December 24, 2026, from https://github.com/anaisbenamor/Capstone-Project---Zillow-Offers---Anais-Ben-Amor

Zillow. (2026b). *Zillow Observed Rent Index (ZORI): Metro and U.S.* [Data set]. Retrieved December 24, 2026, from https://github.com/jk98190/Zillow

Most of the Zillow, Census and OMB files were read from copies that other people posted on GitHub, as the links show. The [README](README.md#checking-the-github-copies) explains how those copies were checked. I wrote most of the code, README, and report myself. I used Claude to review the project, and I am responsible for the final analysis and text.


