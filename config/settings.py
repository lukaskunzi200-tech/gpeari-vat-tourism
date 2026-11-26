"""Central settings. Change values here, not in the code."""
START_YEAR, END_YEAR = 2015, 2024           # analysis window (2025 is downloaded but excluded: preliminary)
DOWNLOAD_FROM, DOWNLOAD_TO = 2015, 2025
EUROSTAT_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"

COUNTRIES = ["PT", "ES", "FR", "IT", "DE"]   # full decomposition (needs real series): Portugal + Covid comparison (Figure 7)
CROSS_SECTION = ["PT", "ES", "FR", "IT", "DE", "EL", "HR", "CY", "MT", "AT"]   # C-efficiency levels (Figure 8)
COUNTRY_NAMES = {"PT": "Portugal", "ES": "Spain", "FR": "France", "IT": "Italy", "DE": "Germany",
                 "EL": "Greece", "HR": "Croatia", "CY": "Cyprus", "MT": "Malta", "AT": "Austria"}
CROSS_SECTION_YEARS = [2019, 2024]          # years with unchanged standard rates in all ten countries

PERIODS = [(2015, 2019), (2019, 2020), (2020, 2022), (2022, 2024), (2015, 2024), (2019, 2024)]   # Figure 5 (and text)
COUNTRY_PERIODS = [(2015, 2024), (2019, 2020), (2020, 2022), (2019, 2024)]                     # Figure 7
NA_CROSSCHECK_YEARS = list(range(2015, 2023))   # domestic-concept household consumption for PT published until 2022
PT_RATES = {"super_reduced": 0.06, "intermediate": 0.13}   # mainland: accommodation 6%, restaurants 13% (Figure 6 range)

# Policy events written above the annual Portuguese charts (Figures 3 and 4)
POLICY_EVENTS = {2020: "Covid VAT relief", 2021: "deferred 2020\npayments", 2023: "'IVA zero'\nfood items"}
