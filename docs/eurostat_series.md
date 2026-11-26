# Table A1 – Eurostat time series

Annual data, 2015–2024, downloaded from the Eurostat dissemination API (JSON-stat). 10 countries = Portugal, Spain, France, Italy, Germany, Greece, Croatia, Cyprus, Malta, Austria. Standard VAT rates are not from Eurostat: see `config/vat_standard_rates.csv`.

| Variable | Dataset | Filter | Unit | Countries | Used for | Retrieved (UTC) | File |
|---|---|---|---|---|---|---|---|
| VAT revenue of general government (D211, S13) | gov_10a_taxag | na_item=D211, sector=S13, unit=MIO_EUR | EUR million | 10 countries | V in all decompositions | 2026-11-05 | data/raw/eurostat/vat.json |
| Gross domestic product (B1GQ) | nama_10_gdp | na_item=B1GQ, unit=CP_MEUR | EUR million, current prices | 10 countries | Y (VAT/GDP) | 2026-11-05 | data/raw/eurostat/gdp_nominal.json |
| Total final consumption expenditure (P3: households, NPISH, government) | nama_10_gdp | na_item=P3, unit=CP_MEUR | EUR million, current prices | 10 countries | C (C-efficiency) | 2026-11-05 | data/raw/eurostat/consumption_nominal.json |
| Real gross domestic product (B1GQ) | nama_10_gdp | na_item=B1GQ, unit=CLV20_MEUR | EUR million, chain-linked volumes (2020) | PT, ES, FR, DE, IT | Y* (GDP deflator) | 2026-11-02 | data/raw/eurostat/gdp_real.json |
| Real total final consumption expenditure (P3) | nama_10_gdp | na_item=P3, unit=CLV20_MEUR | EUR million, chain-linked volumes (2020) | PT, ES, FR, DE, IT | C* (consumption deflator) | 2026-11-02 | data/raw/eurostat/consumption_real.json |
| Final consumption expenditure of households and NPISH (P31_S14_S15) | nama_10_gdp | na_item=P31_S14_S15, unit=CP_MEUR | EUR million, current prices | PT, ES, FR, DE, IT | robustness check (Figure A2) | 2026-11-02 | data/raw/eurostat/household_nominal.json |
| Real final consumption expenditure of households and NPISH (P31_S14_S15) | nama_10_gdp | na_item=P31_S14_S15, unit=CLV20_MEUR | EUR million, chain-linked volumes (2020) | PT | robustness check (Figure A2) | 2026-11-02 | data/raw/eurostat/household_real.json |
| Household consumption, national concept (P31_S14) | nama_10_gdp | na_item=P31_S14, unit=CP_MEUR | EUR million, current prices | 10 countries | net-tourism cross-check (Section 5) | 2026-11-05 | data/raw/eurostat/household_national.json |
| Household consumption on the economic territory, domestic concept (COICOP total) | nama_10_co3_p3 | coicop=TOTAL, unit=CP_MEUR | EUR million, current prices | 10 countries | net-tourism cross-check (Section 5) | 2026-11-05 | data/raw/eurostat/household_domestic.json |
| Balance of payments, travel (SD), credit: spending of non-residents in the country | bop_its6_det | currency=MIO_EUR, bop_item=SD, stk_flow=CRE, partner=WRL_REST | EUR million | 10 countries | X (net tourism) | 2026-11-05 | data/raw/eurostat/travel_credit.json |
| Balance of payments, travel (SD), debit: spending of residents abroad | bop_its6_det | currency=MIO_EUR, bop_item=SD, stk_flow=DEB, partner=WRL_REST | EUR million | 10 countries | D (net tourism) | 2026-11-05 | data/raw/eurostat/travel_debit.json |
