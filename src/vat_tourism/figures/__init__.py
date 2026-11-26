"""Figures of the report. Sources are not printed inside the charts; they are part of the captions below,
which are written to output/figures/captions.md for copying into the report."""
from .. import paths
from . import report, appendix

BOP = "bop_its6_det"
CAPTIONS = {   # file stem: (label, caption, source)
    "fig01_vat_revenue": ("Figure 1", "VAT revenue in Portugal, 2015–2024: (a) EUR billion, (b) % of GDP.", "Eurostat (gov_10a_taxag, nama_10_gdp); own calculations."),
    "fig02_tourism_flows": ("Figure 2", "Travel spending and net tourism, Portugal, 2015–2024: (a) spending of non-residents in Portugal (credit, X) and of residents abroad (debit, D), EUR billion; (b) net tourism n in % of resident consumption net of VAT, balance of payments and national-accounts cross-check.",
                            f"Eurostat ({BOP}, nama_10_gdp, nama_10_co3_p3, gov_10a_taxag); own calculations."),
    "fig03_keen_annual": ("Figure 3", "Annual decomposition of the change in VAT/GDP, Portugal, 2016–2024, in log points. Labels mark the policy events discussed in Section 6.1.", "Eurostat (gov_10a_taxag, nama_10_gdp); own calculations."),
    "fig04_tourism_annual": ("Figure 4", "Annual decomposition of the change in VAT/GDP with tourism, Portugal, 2016–2024, in log points.", f"Eurostat (gov_10a_taxag, nama_10_gdp, {BOP}); own calculations."),
    "fig05_periods": ("Figure 5", "Decomposition of the change in VAT/GDP by period, Portugal, in log points; labels show the tourism contribution.", f"Eurostat (gov_10a_taxag, nama_10_gdp, {BOP}); own calculations."),
    "fig06_visitor_vat": ("Figure 6", "Estimated VAT paid by foreign visitors, Portugal, 2015–2024, EUR billion; labels show the central estimate as a share of VAT revenue.", f"Eurostat ({BOP}, gov_10a_taxag); own calculations."),
    "fig07_covid_countries": ("Figure 7", "Change in C-efficiency 2019–2020 with and without the tourism adjustment, in log points.", f"Eurostat (gov_10a_taxag, nama_10_gdp, {BOP}); European Commission (VAT rates); own calculations."),
    "fig08_cross_section": ("Figure 8", "C-efficiency in 2024 with and without the tourism adjustment, ten EU countries, in %; standard rate in brackets.", f"Eurostat (gov_10a_taxag, nama_10_gdp, {BOP}); European Commission (VAT rates); own calculations."),
    "figA1_c_efficiency_levels": ("Figure A1", "C-efficiency with and without the tourism adjustment, Portugal, 2015–2024, in %.", f"Eurostat (gov_10a_taxag, nama_10_gdp, {BOP}); own calculations."),
    "figA2_consumption_definition": ("Figure A2", "Decomposition of the change in VAT/GDP 2015–2024 for three definitions of consumption, Portugal, in log points.", "Eurostat (gov_10a_taxag, nama_10_gdp); own calculations."),
    "figA3_deflators": ("Figure A3", "Consumption deflators and GDP deflator, Portugal, index 2015 = 100.", "Eurostat (gov_10a_taxag, nama_10_gdp); own calculations."),
}


def write_captions():
    lines = ["# Figure captions", "", "Copy each caption below its figure in the report. File = `output/figures/<file>.svg`.", ""]
    for stem, (label, cap, src) in CAPTIONS.items():
        lines += [f"**{label}.** {cap} *Source:* {src}  ", f"File: `{stem}.svg`", ""]
    (paths.FIGURES / "captions.md").write_text("\n".join(lines))


def run():
    paths.ensure()
    for fn in report.ALL + appendix.ALL: fn()
    assert set(CAPTIONS) == {fn.__name__ for fn in report.ALL + appendix.ALL}, "every figure needs a caption"
    write_captions()
    print(f"  {len(CAPTIONS)} figures written to output/figures (SVG, PNG, data/*.csv, captions.md)")
