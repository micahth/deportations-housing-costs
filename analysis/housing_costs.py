"""Do metro areas with more departures per resident see housing costs fall?

    python analysis/housing_costs.py              # rebuild results and figure from data/metro_panel.csv
    python analysis/housing_costs.py --download   # rebuild data/metro_panel.csv from the pinned sources first

Unit: U.S. metropolitan statistical areas (July 2023 definitions).
Model 1: one exposure, log2 of all departures (formal removals plus voluntary departures) per 100,000 residents.
Model 2: two exposures, formal removals and voluntary departures, entered separately in the same regression.
A departure is counted when its date falls between August 2025 and July 2026, whenever the arrest took place, so recent
arrests are not cut short. Repeat records of one person leaving on one date count once. Each departure is placed in the
metro of the arrest. Both models start with income change and population and then add other controls.
Income change: growth in median household income (Census, 1-year estimates) from 2023 to 2024, before enforcement
increased. Growth from 2024 to 2025 could itself be affected by departures, so it is a robustness check.
"""
import argparse
import hashlib
import re
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
MEDIAN = ROOT / "data/census_median_income.csv"  # Census table B19013, 1-year estimates, downloaded December 29, 2026
BEA = ROOT / "data/bea_county_income.csv"  # trimmed from BEA table CAINC1, released December 2, 2026
PANEL, RESULTS, FIGURES, CACHE = ROOT / "data/metro_panel.csv", ROOT / "results", ROOT / "figures", ROOT / "data/raw"
RAW, MEDIA = "https://raw.githubusercontent.com", "https://media.githubusercontent.com/media"
BPS = "emmamurphy13/Assignment2_Advanced_Data/e21407bacd18a96cf3cc0ea60f4d544432977c44/raw_data/census/bps_county"
SOURCES = {  # name: (pinned URL, SHA-256)
    "arrests.parquet": (f"{MEDIA}/deportationdata/ice/539c44a4f12d925239cc09f8a84925b625ea54b4/data/arrests-latest.parquet",
                        "47a6deeb2ac24f5228fb503e3467f2a2a28a992d10d0ea2c78cdd78808e16b12"),
    "zori.csv": (f"{RAW}/jk98190/Zillow/24bad63fc10813554c74df1d3d6c6982efad71b4/Metro_zori_uc_sfrcondomfr_sm_month.csv",
                 "4177880bb6a7df096024dd8bb1d725d2892dbcc4fd42a00984cbafd0b22f4c38"),
    "zhvi.csv": (f"{RAW}/anaisbenamor/Capstone-Project---Zillow-Offers---Anais-Ben-Amor/3887beee38a6c3cf152a6cfdbec7687bf85af137/zillow_zhvi_metro.csv",
                 "e111f2a1789003c6663ce15397da62f9d9e1630842860581cf9c729ae5958964"),
    "acs2024.parquet": (f"{RAW}/coreysparks/county_race_ethnicity/39802417adb889e885b8de69d49d27862c4c314a/data/processed/county_race_ethnicity_2024.parquet",
                        "25c5d6db5cde5aa1d41a43390d8c7a82e30e923038500b63d47fe2fa62647cb4"),
    "list1_2023.xlsx": (f"{RAW}/jenniferpeebles/omb_msas_historical_delineation/d3a2e5f79b471318dfea91db0c384e5e02857863/data/raw/list1_2023.xlsx",
                        "952c4b1e78acbb54e6ec9412434b7602fedacbf021736351a63c181bdb753629"),
    "acs5_2019_county.csv": (f"{RAW}/1iiiiii/Housing-Affordability-Map/5de255145f9afffcb0524b4884c3ef6c6f82c1ab/data/raw/acs5_2019_county.csv",
                             "c9a78a394b537998d16b938cc317ba7f3ba87d1174d289e169a2bc7c890cbd94"),
    "acs5_2024_county.csv": (f"{RAW}/1iiiiii/Housing-Affordability-Map/5de255145f9afffcb0524b4884c3ef6c6f82c1ab/data/raw/acs5_2024_county.csv",
                             "65ffa1858aa220e7f28e526f8f605b3ad7112179d0c4214248b0a982c65dd801"),
    "co2021a.txt": (f"{RAW}/{BPS}/co2021a.txt", "ce2c9aa7b7c036ddbc99d6dc398ddf71e4a0ad0fc2782db883b559ca264f14b6"),
    "co2022a.txt": (f"{RAW}/{BPS}/co2022a.txt", "0a88c16861ede81b04f8785e1c626e772510f33f1de9452f7592d86d308e2b5c"),
    "co2023a.txt": (f"{RAW}/{BPS}/co2023a.txt", "fab11d759e905ff61838b8dfa41c0f2082e150cad07a20c65ddd620a007aa158"),
    "co2024a.txt": (f"{RAW}/{BPS}/co2024a.txt", "a64c2dd19be96c469763c10d637575a584ef16a6878f451bba80c847bcafc8c6"),
}
REGIONS = {
    "Northeast": "CT ME MA NH RI VT NJ NY PA", "Midwest": "IL IN MI OH WI IA KS MN MO NE ND SD",
    "South": "DE DC FL GA MD NC SC VA WV AL KY MS TN AR LA OK TX", "West": "AZ CO ID MT NV NM UT WY AK CA HI OR WA"}
# Census used Connecticut's old counties in the 2021-2022 permit files and planning regions afterwards.
OLD_CT = {"09001": "14860", "09003": "25540", "09007": "25540", "09013": "25540", "09009": "35300", "09011": "35980"}
# BEA combines these counties and independent cities; each is placed in the metro of its lead county.
BEA_COMBINED = {
    "15901": "15009", "51901": "51003", "51903": "51005", "51907": "51015", "51911": "51031", "51913": "51035", "51918": "51053",
    "51919": "51059", "51921": "51069", "51923": "51081", "51929": "51089", "51931": "51095", "51933": "51121", "51939": "51143",
    "51941": "51149", "51942": "51153", "51944": "51161", "51945": "51163", "51947": "51165", "51949": "51175", "51951": "51177",
    "51953": "51191", "51955": "51195", "51958": "51199"}
ALIASES = {"Poughkeepsie, NY": "Kiryas Joel-Poughkeepsie-Newburgh, NY", "The Villages, FL": "Wildwood-The Villages, FL",
           "Prescott, AZ": "Prescott Valley-Prescott, AZ", "Prescott Valley, AZ": "Prescott Valley-Prescott, AZ"}
BORDER = ["29700", "20940", "20580", "15180", "21340", "32580", "29740", "49740", "41740"]
YEARS = range(2018, 2026)
REMOVED = ["8-Excluded/Removed - Inadmissibility", "8-Excluded/Deported/Removed", "6-Deported/Removed - Deportability"]
VOLUNTARY = ["3-Voluntary Departure Confirmed", "9-VR Witnessed", "0-Withdrawal Permitted - I-275 Issued"]
MODELS = {"Model 1: all departures": ["log_departed"], "Model 2: removals and voluntary departures": ["log_removed", "log_voluntary"]}
BASE = "income_change + log_pop"
CONTROLS = BASE + " + permits + multifamily + noncitizen + region"  # for by-year comparisons: nothing that overlaps the tested years
# {o} is rent or home. Each step adds to the one before it.
SPECS = {
    "Income change and population": BASE,
    "+ new construction": BASE + " + permits + multifamily",
    "+ earlier growth, non-citizen share, region (full controls)":
        BASE + " + permits + multifamily + {o}2024 + noncitizen + boom + region",
}


def fetch(name):
    url, expected = SOURCES[name]
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if not path.exists():
        print("downloading", name)
        urllib.request.urlretrieve(url, path)
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"checksum mismatch for {name}: {actual}")
    return path


def zillow(name, metros):
    """Zillow metro file as a CBSA x month table. Zillow names a metro by its first city and first state."""
    data = pd.read_csv(fetch(name)).query("RegionType == 'msa'")
    title = data.RegionName.map(ALIASES)
    data = data.copy().assign(cbsa=title.map(metros.set_index("title").cbsa).fillna(data.RegionName.map(metros.set_index("key").cbsa)))
    data = data.dropna(subset=["cbsa"]).set_index("cbsa").filter(regex=r"^\d{4}-").astype(float)
    data.columns = [column[:7] for column in data.columns]
    return data


def build_panel():
    counties = pd.read_excel(fetch("list1_2023.xlsx"), header=2, dtype=str).dropna(subset=["FIPS County Code"])
    counties = counties[counties["Metropolitan/Micropolitan Statistical Area"].str.startswith("Metro")]
    counties["fips"] = counties["FIPS State Code"].str.zfill(2) + counties["FIPS County Code"].str.zfill(3)
    to_metro = {**dict(zip(counties.fips, counties["CBSA Code"])), **OLD_CT}
    metros = counties[["CBSA Code", "CBSA Title"]].drop_duplicates().set_axis(["cbsa", "title"], axis=1)
    first_city = metros.title.str.rsplit(", ", n=1).str[0].map(lambda c: re.split(r"--|-|/", c)[0])
    metros["state"] = metros.title.str.extract(r", ([A-Z]{2})")[0]
    metros["key"] = first_city + ", " + metros.state

    acs = pd.read_parquet(fetch("acs2024.parquet"))
    acs["cbsa"] = acs.fips.astype(str).str.zfill(5).map(to_metro)
    acs["noncitizens"] = acs.total_pop * acs.pct_noncitizen_pop / 100
    panel = acs.groupby("cbsa").agg(population=("total_pop", "sum"), noncitizens=("noncitizens", "sum"))

    permits = []
    for year in range(2021, 2025):
        raw = pd.read_csv(fetch(f"co{year}a.txt"), skiprows=3, header=None, dtype={1: str, 2: str}, encoding="latin-1")
        fips = raw[1].str.strip().str.zfill(2) + raw[2].str.strip().str.zfill(3)
        permits.append(pd.DataFrame({"cbsa": fips.map(to_metro), "mf": raw[16], "all": raw[7] + raw[10] + raw[13] + raw[16]}))
    permits = pd.concat(permits).groupby("cbsa").sum()
    panel["permits"] = permits["all"] / panel.population * 1000
    panel["multifamily"] = permits["mf"] / panel.population * 1000
    panel["noncitizen"] = 100 * panel.noncitizens / panel.population

    income = {}
    for year in (2019, 2024):  # 5-year averages: 2015-2019 and 2020-2024
        table = pd.read_csv(fetch(f"acs5_{year}_county.csv"), dtype={"state": str, "county": str})
        table["cbsa"] = (table.state + table.county).map(to_metro)
        table = table[(table.B19013_001E > 0) & table.cbsa.notna()]
        total = (table.B19013_001E * table.B01003_001E).groupby(table.cbsa).sum()
        income[year] = total / table.B01003_001E.groupby(table.cbsa).sum()  # population-weighted county medians
    panel["income_2019"], panel["income_2024"] = income[2019], income[2024]
    panel["median_income_change"] = 100 * np.log(panel.income_2024 / panel.income_2019)
    median = pd.read_csv(MEDIAN, dtype={"cbsa": str}).set_index("cbsa")
    for year in range(2023, 2026):
        panel[f"median_change_{year - 1}_{year}"] = 100 * np.log(median[f"median_{year}"] / median[f"median_{year - 1}"])
    bea = pd.read_csv(BEA, dtype={"fips": str})
    bea["cbsa"] = bea.fips.replace(BEA_COMBINED).map(to_metro)
    for year in [*YEARS, 2026]:
        # Connecticut switches from counties to planning regions in 2024, so use only areas reported in both years.
        both = bea.dropna(subset=[f"income_thousands_{year - 2}", f"income_thousands_{year - 1}"]).groupby("cbsa").sum(numeric_only=True)
        per_person = {y: both[f"income_thousands_{y}"] / both[f"population_{y}"] for y in (year - 2, year - 1)}
        panel[f"income_change_{year}"] = 100 * np.log(per_person[year - 1] / per_person[year - 2])

    code, kind = "apprehension_core_based_statistical_area_code", "apprehension_method_simple"
    arrests = pd.read_parquet(fetch("arrests.parquet"), columns=["apprehension_date", "departed_date", "case_status", "duplicate_drop_row", "unique_identifier", code, kind])
    arrests = arrests[~arrests.duplicate_drop_row.astype(bool)]
    date = pd.to_datetime(arrests.apprehension_date)
    window = date.ge("2025-08-01") & date.lt("2026-08-01")
    print(f"arrest records Aug 2025-Jul 2026: {window.sum():,}; with a metro or micro area: {arrests.loc[window, code].notna().mean():.1%}")
    departed = pd.to_datetime(arrests.departed_date, errors="coerce")
    # One row per person per departure date (the latest arrest), and none dated before the arrest.
    order = pd.DataFrame({"person": arrests.unique_identifier, "departed": departed, "date": date}).sort_values("date", kind="stable")
    repeat = (order.person.notna() & order.departed.notna() & order.duplicated(["person", "departed"], keep="last")).reindex(arrests.index)
    in_window = departed.ge("2025-08-01") & departed.lt("2026-08-01") & arrests.case_status.isin(REMOVED + VOLUNTARY)
    impossible = departed < date.dt.normalize()
    print(f"departure records: {in_window.sum():,}; repeats dropped: {(in_window & repeat).sum():,}; "
          f"dated before the arrest and dropped: {(in_window & ~repeat & impossible).sum():,}")
    valid = ~repeat & ~impossible
    left = departed.ge("2025-08-01") & departed.lt("2026-08-01") & valid
    since = departed.ge("2025-01-20") & departed.lt("2026-08-01") & valid
    removed, voluntary = left & arrests.case_status.isin(REMOVED), left & arrests.case_status.isin(VOLUNTARY)
    print(f"arrested before August 2025: {((removed | voluntary) & date.lt('2025-08-01')).sum():,}")
    print(f"formal removals: {removed.sum():,}; voluntary departures: {voluntary.sum():,}; "
          f"with a metro or micro area: {arrests.loc[removed | voluntary, code].notna().mean():.1%}")
    masks = {"removed": removed, "voluntary": voluntary, "arrests": window,
             "removed_since_jan": since & arrests.case_status.isin(REMOVED), "voluntary_since_jan": since & arrests.case_status.isin(VOLUNTARY),
             "arrests_at_large": window & arrests[kind].eq("At-Large Arrest"),
             "arrests_jail_287g": window & arrests[kind].isin(["Custodial Arrest", "287(g) Program"]),
             "arrests_2024": date.dt.year.eq(2024), "arrests_feb25_jul26": date.ge("2025-02-01") & date.lt("2026-08-01")}
    for name, mask in masks.items():
        panel[name] = arrests.loc[mask, code].astype(str).value_counts().reindex(panel.index, fill_value=0)
    panel["departed"] = panel.removed + panel.voluntary
    panel["departed_since_jan"] = panel.removed_since_jan + panel.voluntary_since_jan
    panel["departure_rate"] = panel.departed / panel.population * 1e5
    panel["arrest_rate"] = panel.arrests / panel.population * 1e5

    growth = lambda table, start, end: 100 * np.log(table[end] / table[start])
    for outcome, source in {"rent": "zori.csv", "home": "zhvi.csv"}.items():
        table = zillow(source, metros)
        for year in [*YEARS, 2026]:
            panel[f"{outcome}{year}"] = growth(table, f"{year - 1}-08", f"{year}-08")
        panel[f"{outcome}_2yr"] = growth(table, "2024-08", "2026-08")
        if outcome == "home":
            panel["boom"] = growth(table, "2020-02", "2022-06")
    panel = metros.drop(columns="key").merge(panel.reset_index(), on="cbsa").query("state != 'PR'")
    panel.insert(3, "region", panel.state.map({s: r for r, states in REGIONS.items() for s in states.split()}))
    panel.round(6).to_csv(PANEL, index=False)


def load_panel():
    data = pd.read_csv(PANEL, dtype={"cbsa": str})
    data = data[data.arrests > 0].dropna(subset=["rent2026", "rent2024", "home2026", "home2024", "boom"]).copy()
    data["income_change"] = data.median_change_2023_2024
    data["log_pop"], data["log_rate"] = np.log(data.population), np.log2(data.arrest_rate)
    for name in ("departed", "removed", "voluntary", "departed_since_jan", "removed_since_jan", "voluntary_since_jan"):
        # 0.5 added because some metros have no voluntary departures
        data[f"log_{name}"] = np.log2((data[name] + 0.5) / data.population * 1e5)
    data["log_per_noncitizen"] = np.log2(data.departed / data.noncitizens)
    for outcome in ("rent", "home"):
        data[f"{outcome}_acceleration"] = data[f"{outcome}2026"] - data[f"{outcome}2024"]
    return data


def fit(data, y, exposures, rhs, weighted=False):
    weights = data.population if weighted else np.ones(len(data))
    return smf.wls(f"{y} ~ {' + '.join(exposures)} + {rhs}", data, weights=weights).fit(
        cov_type="cluster", cov_kwds={"groups": data.state.astype("category").cat.codes}, use_t=True)


def rows(fitted, terms, **labels):
    limits = fitted.conf_int()
    return [{**labels, "variable": t, "estimate": fitted.params[t], "ci_low": limits.loc[t, 0], "ci_high": limits.loc[t, 1],
             "p": fitted.pvalues[t], "metros": int(fitted.nobs), "r2": fitted.rsquared} for t in terms]


def run(data):
    main, by_year, checks = [], [], []
    big, bay = data[data.population > 5e5], data[~data.cbsa.isin(["41860", "41940"])]
    for o in ("rent", "home"):
        y, full = f"{o}2026", list(SPECS.values())[-1].format(o=o)
        for name, exposures in MODELS.items():
            for spec, rhs in SPECS.items():
                model = fit(data, y, exposures, rhs.format(o=o))
                terms = [t for t in model.params.index if t != "Intercept"]  # every coefficient, not just the exposures
                main += rows(model, terms, outcome=o, model=name, spec=spec)
            for year, measure in [(y, "Income per person") for y in [*YEARS, 2026]] + [(y, "Median household income") for y in (2024, 2025, 2026)]:
                income = f"income_change_{year}" if measure == "Income per person" else "median_change_2022_2023" if year == 2024 else "median_change_2023_2024"
                for sample, weighted in (("All metros", False), ("Population-weighted", True)):
                    for spec, rhs in (("Income change and population", BASE), ("With construction, non-citizen share, region", CONTROLS)):
                        used = data.assign(income_change=data[income]).dropna(subset=[f"{o}{year}", "income_change"])
                        by_year += rows(fit(used, f"{o}{year}", exposures, rhs, weighted), exposures, outcome=o, model=name,
                                        year_to_august=year, income_measure=measure, sample=sample, spec=spec)
            since = [f"{x}_since_jan" for x in exposures]
            tests = {
                "Whole crackdown: departures since Jan 20, 2025, growth Aug 2024-Aug 2026": dict(y=f"{o}_2yr", exposures=since),
                "Whole crackdown, income change and population only": dict(y=f"{o}_2yr", exposures=since, rhs=BASE),
                "Whole crackdown, with new construction": dict(y=f"{o}_2yr", exposures=since, rhs=SPECS["+ new construction"]),
                "Departures since Jan 20, 2025, growth Aug 2025-Aug 2026": dict(exposures=since),
                "Without region": dict(rhs=full.replace(" + region", "")),
                "State fixed effects": dict(rhs=full.replace("+ region", "+ state")),
                "Without metros with fewer than 10 departures": dict(data=data[data.departed >= 10]),
                "Without border metros": dict(data=data[~data.cbsa.isin(BORDER)]), "Metros of 500,000+": dict(data=big),
                "Income per person change, 2024-25": dict(data=data.assign(income_change=data.income_change_2026)),
                "Median income change 2024-25, during the crackdown": dict(data=data.assign(income_change=data.median_change_2024_2025)),
                "Five-year median income change, 2015-19 to 2020-24": dict(data=data.assign(income_change=data.median_income_change)),
                "Without the 5 largest rises and falls": dict(data=data[data[y].rank().between(6, len(data) - 5)]),
                "Population-weighted": dict(weighted=True),
                "Population-weighted, no San Francisco or San Jose": dict(data=bay, weighted=True),
                "Metros of 500,000+, no San Francisco or San Jose": dict(data=bay[bay.population > 5e5]),
                "Change in growth since 2024": dict(y=f"{o}_acceleration", rhs=CONTROLS),
                "Change in growth since 2024, population-weighted": dict(y=f"{o}_acceleration", rhs=CONTROLS, weighted=True),
            }
            if len(exposures) == 1:
                tests |= {"Arrests instead of departures": dict(exposures=["log_rate"]),
                          "Departures per non-citizen": dict(exposures=["log_per_noncitizen"])}
            for check, changes in tests.items():
                options = {"data": data, "y": y, "exposures": exposures, "rhs": full, **changes}
                checks += rows(fit(**options), options["exposures"], outcome=o, model=name, check=check)
    fifths = data.assign(fifth=pd.qcut(data.departure_rate, 5, labels=range(1, 6))).groupby("fifth", observed=True).agg(
        metros=("cbsa", "size"), median_departure_rate=("departure_rate", "median"), rent_change=("rent2026", "mean"),
        rent_change_2024=("rent2024", "mean"), metros_rent_fell=("rent2026", lambda s: (s < 0).sum()),
        home_change=("home2026", "mean"), home_change_2024=("home2024", "mean"),
        metros_home_fell=("home2026", lambda s: (s < 0).sum()), permits_per_1000=("permits", "mean"),
        income_change=("income_change", "median")).reset_index()
    return {"main_models": pd.DataFrame(main), "by_year": pd.DataFrame(by_year), "robustness": pd.DataFrame(checks),
            "departure_rate_fifths": fifths}


def placebo(data, draws=1999, seed=2026):
    """Coefficient for the year to August 2026 minus the one for the year to August 2024, resampling whole states."""
    data = data.dropna(subset=["median_change_2022_2023"]).reset_index(drop=True)
    now, before = data, data.assign(income_change=data.median_change_2022_2023)
    specs = {"Income change and population": BASE, "+ new construction": SPECS["+ new construction"],
             "With construction, non-citizen share, region": CONTROLS}
    members = [np.flatnonzero(data.state == s) for s in data.state.unique()]
    out = []
    for o in ("rent", "home"):
        for name, exposures in MODELS.items():
            for spec, rhs in specs.items():
                for weighted in (False, True):
                    X = [smf.ols(f"{o}2026 ~ {' + '.join(exposures)} + {rhs}", f).data.exog for f in (now, before)]
                    names = smf.ols(f"{o}2026 ~ {' + '.join(exposures)} + {rhs}", now).exog_names
                    y, w = [data[f"{o}2026"].to_numpy(), data[f"{o}2024"].to_numpy()], np.sqrt(data.population.to_numpy()) if weighted else np.ones(len(data))
                    at = [names.index(e) for e in exposures]
                    solve = lambda k, i: np.linalg.lstsq(X[k][i] * w[i, None], y[k][i] * w[i], rcond=None)[0][at]
                    everyone, rng = np.arange(len(data)), np.random.default_rng(seed)
                    sample = [np.concatenate([members[m] for m in rng.integers(len(members), size=len(members))]) for _ in range(draws)]
                    difference = np.array([solve(0, i) - solve(1, i) for i in sample])
                    a, b = solve(0, everyone), solve(1, everyone)
                    for n, e in enumerate(exposures):
                        low, high = np.percentile(difference[:, n], [2.5, 97.5])
                        out.append({"outcome": o, "model": name, "spec": spec, "weighting": "Population" if weighted else "Unweighted", "variable": e,
                                    "year_to_aug_2026": a[n], "year_to_aug_2024": b[n], "difference": a[n] - b[n], "ci_low": low, "ci_high": high, "metros": len(data)})
    return pd.DataFrame(out)


def leave_one_out(data):
    """Population-weighted Model 1 with full controls, dropping each metro of 500,000 or more in turn."""
    full = list(SPECS.values())[-1].format(o="rent")
    drops = [("(all metros kept)", data)] + [(t, data[data.title != t]) for t in data[data.population > 5e5].sort_values("population", ascending=False).title]
    return pd.DataFrame([{"dropped": t, **rows(fit(f, "rent2026", ["log_departed"], full, True), ["log_departed"])[0]} for t, f in drops])


def joint_tests(data):
    """Model 2: are both departure coefficients zero, and what is their sum (doubling both)?"""
    out = []
    for o in ("rent", "home"):
        for spec, rhs in {**SPECS, "Full controls with state fixed effects": list(SPECS.values())[-1].replace("+ region", "+ state")}.items():
            model = fit(data, f"{o}2026", ["log_removed", "log_voluntary"], rhs.format(o=o))
            total = model.t_test("log_removed + log_voluntary = 0")
            low, high = total.conf_int()[0]
            out.append({"outcome": o, "spec": spec, "joint_p": float(model.f_test("log_removed = 0, log_voluntary = 0").pvalue),
                        "sum": float(total.effect[0]), "ci_low": low, "ci_high": high})
    return pd.DataFrame(out)


def figure(data, by_year, labels=("San Antonio", "Atlanta", "Houston", "San Francisco", "Detroit", "Laredo", "Austin")):
    blue, orange, grey = "#1F5FA8", "#C4541A", "#6B6B6B"
    fig, (a, b) = plt.subplots(2, 1, figsize=(6, 8.4), layout="constrained")
    a.axhline(0, color=grey, lw=1)
    a.scatter(data.departure_rate, data.rent2026, s=np.sqrt(data.population) / 45, color=blue, alpha=0.35, lw=0)
    grid = np.linspace(data.log_departed.min(), data.log_departed.max(), 50)
    line = smf.ols("rent2026 ~ log_departed", data).fit(cov_type="cluster", cov_kwds={"groups": data.state.astype("category").cat.codes})
    band = line.get_prediction(pd.DataFrame({"log_departed": grid})).summary_frame()
    a.plot(2 ** grid, band["mean"], color="black", lw=1.6)
    a.fill_between(2 ** grid, band.mean_ci_lower, band.mean_ci_upper, color="black", alpha=0.15, lw=0)
    offsets = {"San Antonio": (22, -4), "Atlanta": (14, 34), "Houston": (26, 40), "San Francisco": (12, 8), "Detroit": (-88, -44),
               "Laredo": (-14, 14), "Austin": (-64, -16)}
    for city in labels:
        row = data[data.title.str.startswith(city)].iloc[0]
        a.scatter(row.departure_rate, row.rent2026, s=np.sqrt(row.population) / 45, facecolor=blue, edgecolor="black", lw=0.9, zorder=4)
        a.annotate(city, (row.departure_rate, row.rent2026), xytext=offsets[city], textcoords="offset points", fontsize=9,
                   arrowprops=dict(arrowstyle="-", color=grey, lw=0.7, shrinkA=0, shrinkB=2), zorder=5,
                   bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.8))
    a.set_xscale("log")
    ticks = [2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
    a.set_xticks(ticks, [f"{t // 1000}k" if t >= 1000 else str(t) for t in ticks])
    a.minorticks_off()
    a.margins(0.05)
    a.set_ylim(-4.5, None)
    a.set_xlabel("Departures per 100,000 residents, Aug 2025-Jul 2026 (log scale)")
    a.set_ylabel("Rent change, Aug 2025-Aug 2026 (%)")
    a.set_title("Rents rose more slowly where departures were higher,\nbut they rarely fell")

    rent = by_year[(by_year.outcome == "rent") & (by_year.income_measure == "Income per person") & (by_year["sample"] == "All metros") & (by_year.variable == "log_departed") & (by_year.year_to_august >= 2022)]
    b.axhline(0, color=grey, lw=1)
    b.axvspan(2024.5, 2026.5, color="#EDEDED", lw=0, zorder=0)
    for name, shift, color, marker, label in (("Income change and population", -0.09, orange, "o", "Adjusted for income per person and population"),
                                              ("With construction, non-citizen share, region", 0.09, blue, "s", "Also adjusted for construction, non-citizen share, region")):
        r = rent[rent.spec == name]
        b.errorbar(r.year_to_august + shift, r.estimate, yerr=[r.estimate - r.ci_low, r.ci_high - r.estimate], fmt=marker,
                   color=color, ms=6, lw=1.5, capsize=3, label=label)
    b.set_xticks(range(2022, 2027), [f"Aug {y}" for y in range(2022, 2027)])
    b.set_xlim(2021.5, 2026.5)
    b.set_ylim(-0.75, 0.82)
    b.text(2025.5, 0.74, "Includes 2025-26 crackdown", ha="center", va="top", fontsize=9)
    b.set_xlabel("Rent growth over the 12 months ending")
    b.set_ylabel("Rent growth difference per doubling\nof the 2025-26 departure rate (points)")
    b.set_title("The same gap was there before the crackdown")
    fig.legend(*b.get_legend_handles_labels(), loc="outside lower center", ncols=1)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="rebuild the metro table from the pinned sources")
    if parser.parse_args().download:
        build_panel()
    data = load_panel()
    results = {**run(data), "placebo_difference": placebo(data), "leave_one_out": leave_one_out(data), "joint_tests": joint_tests(data)}
    RESULTS.mkdir(exist_ok=True)
    FIGURES.mkdir(exist_ok=True)
    for name, table in results.items():
        table.round(4).to_csv(RESULTS / f"{name}.csv", index=False)
    plt.rcParams.update({"font.size": 10, "axes.titlesize": 11.5, "axes.titlelocation": "left", "axes.spines.top": False,
                         "axes.spines.right": False, "legend.frameon": False, "legend.fontsize": 9})
    figure(data, results["by_year"]).savefig(FIGURES / "departures_and_rents.png", dpi=200)
    table = results["main_models"]
    print(table[table.variable.str.startswith("log_") | (table.variable == "income_change")].drop(columns="r2").round(3).to_string(index=False))


if __name__ == "__main__":
    main()
