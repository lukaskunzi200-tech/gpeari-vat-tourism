# Tourism effects in the Keen decomposition of VAT revenue: Portugal, 2015–2024

Code and data for the intermediary report **"GPEARI Project: VAT decomposition in Portugal"**
(Lukas Kunzi and Lukas Otto, NOVA Economics Club, November 2026).

**Research question:** how do tourism effects change the decomposition of Portuguese VAT revenue when they are
introduced explicitly into Keen's (2013) decomposition based on national accounts?

One command reproduces every number, table and figure of the report from archived Eurostat data and checks the result.

## Method in short

Keen (2013) writes VAT revenue relative to GDP as a product of factors. With VAT-exclusive consumption, real volumes and
deflators (report Sections 3.1 and 4.1):

$$\frac{V}{Y}=\tau_s\,E^C\,\frac{C^{\ast}}{Y^{\ast}}\,\frac{P}{P_Y},\qquad E^C=\frac{V}{\tau_s\,(C-V)}$$

National-accounts consumption $C$ follows the national concept: it includes residents' spending abroad (travel debit $D$)
and excludes visitors' spending in Portugal (travel credit $X$), while VAT revenue $V$ includes the VAT that visitors pay.
With net tourism $N = X - D$ from the balance of payments, the C-efficiency ratio splits exactly into C-efficiency on the
domestic base $E^T$ and a tourism factor (Section 4.2):

$$E^T=\frac{V}{\tau_s\,(C-V+N)},\qquad E^C=E^T\,(1+n),\qquad n=\frac{N}{C-V}$$

Taking log changes gives five contributions that add up exactly to the change in VAT/GDP:

$$\widehat{V/Y}=\hat\tau_s+\widehat{E^T}+\widehat{(1+n)}+\widehat{C^{\ast}/Y^{\ast}}+\widehat{P/P_Y}$$

$C$ is total final consumption expenditure (P3: households, NPISH and government). Household and NPISH consumption
(P31_S14_S15) is used as a robustness check (Figure A2).

## Main results

| | |
|---|---|
| Change in VAT/GDP 2015–2024 | +4.8 log points |
| … of which tourism-adjusted C-efficiency / net tourism | +9.6 / +4.0 |
| … of which real consumption / relative prices | −2.8 / −6.0 |
| Covid 2019–2020: Keen C-efficiency vs. tourism-adjusted | −7.7 vs. −2.8 log points |
| C-efficiency 2024: Keen vs. tourism-adjusted (net tourism n = 10.5%) | 57.4% vs. 52.0% |
| VAT paid by foreign visitors 2024 (central estimate, range) | EUR 3.0 bn (1.6–3.2), 11% of VAT revenue |

## Quick start

```bash
git clone https://github.com/lukaskunzi200-tech/gpeari-vat-tourism.git
cd gpeari-vat-tourism
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_all.py                  # offline, from the archived data in data/raw (a few seconds)
python -m pytest tests             # tests of the decomposition methods
```

The run ends with `94/94 checks passed`: every decomposition adds up exactly, and 82 key results equal the numbers in
the report (`reference/expected_results.json`).

`python run_all.py --download` first downloads fresh data from the Eurostat API. If Eurostat has revised its data,
the report-value checks then show the differences; failed identity checks would always mean a code error.

## Figures of the report

Charts are black and white SVG files (PNG copies for quick viewing). Sources are not printed inside the charts; each
caption with its source is in [`output/figures/captions.md`](output/figures/captions.md), and the numbers behind every chart
are in `output/figures/data/`.

| Report | File (`output/figures/`) | Code (`src/vat_tourism/figures/`) | Table (`output/tables/`) |
|---|---|---|---|
| Figure 1 | `fig01_vat_revenue.svg` | `report.fig01_vat_revenue` | `keen_pt_factors.csv` |
| Figure 2 | `fig02_tourism_flows.svg` | `report.fig02_tourism_flows` | `tourism_pt_factors.csv`, `tourism_na_crosscheck.csv` |
| Figure 3 | `fig03_keen_annual.svg` | `report.fig03_keen_annual` | `keen_pt_annual.csv` |
| Figure 4 | `fig04_tourism_annual.svg` | `report.fig04_tourism_annual` | `tourism_pt_annual.csv` |
| Figure 5 | `fig05_periods.svg` | `report.fig05_periods` | `tourism_pt_periods.csv` |
| Figure 6 | `fig06_visitor_vat.svg` | `report.fig06_visitor_vat` | `tourism_pt_visitor_vat.csv` |
| Figure 7 | `fig07_covid_countries.svg` | `report.fig07_covid_countries` | `tourism_countries_periods.csv` |
| Figure 8 | `fig08_cross_section.svg` | `report.fig08_cross_section` | `tourism_cross_section.csv` |
| Figure A1 | `figA1_c_efficiency_levels.svg` | `appendix.figA1_c_efficiency_levels` | `tourism_pt_factors.csv` |
| Figure A2 | `figA2_consumption_definition.svg` | `appendix.figA2_consumption_definition` | `robustness_consumption_definition.csv` |
| Figure A3 | `figA3_deflators.svg` | `appendix.figA3_deflators` | `keen_pt_factors.csv` |

## Data

All series are annual Eurostat data, 2015–2024. The full list with dataset codes and filters (report Table A1) is
generated from the configuration: [`docs/eurostat_series.md`](docs/eurostat_series.md).

| Dataset | Content |
|---|---|
| `gov_10a_taxag` | VAT revenue (D211, general government) |
| `nama_10_gdp` | GDP, total final consumption (P3), household consumption; current prices and chain-linked volumes |
| `nama_10_co3_p3` | household consumption on the economic territory (domestic concept; cross-check of net tourism) |
| `bop_its6_det` | balance of payments, travel credit (X) and debit (D) |

The raw API responses are archived unchanged in `data/raw/eurostat/` (downloaded 2 and 5 November 2026);
`MANIFEST.json` records the URL, the download time and a SHA-256 hash of every file, and the pipeline stops if a file
has changed. Standard VAT rates are in `config/vat_standard_rates.csv`.

## Repository structure

```
run_all.py                   one command: data -> results -> figures -> series list -> checks
requirements.txt             package versions (tested with Python 3.12)
config/
  settings.py                years, countries, periods, policy events (change here, not in the code)
  eurostat_series.csv        which Eurostat series are used (dataset, filters, countries)
  vat_standard_rates.csv     standard VAT rates by country and year, with sources
data/raw/eurostat/           archived API responses + MANIFEST.json
src/vat_tourism/
  download.py                Eurostat API download and hash check
  data.py                    raw files -> panel (data/processed/panel.csv)
  keen.py                    Keen decomposition (Sections 3.1, 4.1)
  tourism.py                 tourism adjustment, VAT paid by visitors, cross-section (Sections 4.2, 4.3)
  results.py                 all result tables
  figures/                   style.py, report.py (Figures 1-8), appendix.py (A1-A3), captions
  series_list.py             Table A1 (docs/eurostat_series.md)
  checks.py                  identities and comparison with the report values
tests/test_identities.py     tests of the methods on artificial data
reference/expected_results.json   key results of the report
output/tables, output/figures     results (committed, so they can be viewed without running the code)
```

## Notes

* The decomposition is an accounting identity, not a causal analysis.
* The estimate of VAT paid by foreign visitors (Figure 6) assumes an effective rate on visitors' spending; the central
  value uses the average effective rate on the domestic base and the range all spending at 6% or at 13%.
* Germany 2020: the standard rate is set to the simple average of 19% and 16% (17.5%).

## Reference

Keen, M. (2013). "The Anatomy of the VAT." *National Tax Journal* 66(2): 423–446 (IMF Working Paper 13/111).
