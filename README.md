# Tourism effects in the Keen decomposition of VAT revenue (Portugal, 2015–2024)

Code for the report "GPEARI Project: VAT decomposition in Portugal" (Lukas Kunzi and Lukas Otto, NOVA Economics Club, 2026).

```bash
pip install -r requirements.txt     # Python 3.12
python run_all.py                   # archived Eurostat data -> tables and figures; ends with "94/94 checks passed"
python run_all.py --download        # same, with fresh data from the Eurostat API
```

Figures of the report: `output/figures/` (SVG). Settings: `config/`. Code: `src/vat_tourism/`.
