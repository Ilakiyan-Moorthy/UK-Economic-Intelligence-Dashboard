# UK Economic Intelligence Dashboard

An interactive Python dashboard for tracking UK macroeconomic conditions using official ONS and Bank of England data.

## Features
- Five headline indicators, latest observation cards and historical charts
- Date and indicator filters, CPI target reference and CSV export
- Cached API requests with explicit source failure reporting

## Run locally or in GitHub Codespaces

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run app.py --server.address 0.0.0.0
```
Open the forwarded port 8501 in Codespaces.

## Sources and methodology

| Indicator | Series | Frequency |
|---|---|---|
| CPI annual inflation | ONS D7G7 / MM23 | Monthly |
| Real GDP quarter-on-quarter growth | ONS IHYQ / QNA | Quarterly |
| Unemployment rate, 16+, seasonally adjusted | ONS MGSX / LMS | Rolling three months |
| Nominal total pay annual growth | ONS KAC3 / LMS | Rolling three months |
| Official Bank Rate | BoE IUDERB3 | Daily observations |

[ONS time series](https://www.ons.gov.uk/timeseriestool) · [Bank of England database](https://www.bankofengland.co.uk/boeapps/database/)

ONS data are subject to the Open Government Licence where applicable; Bank of England data are subject to its own terms. The dashboard preserves native observation frequencies, drops non-numeric observations and does not interpolate or fabricate missing data. Latest observations may refer to different periods. Revisions, release lags and differing definitions limit comparisons; correlations do not establish causality. No real-time vintage backtesting is implied.

## Validation
The included unit tests check monthly and quarterly parsing using synthetic fixtures. Live endpoint availability must be verified in an internet-enabled environment. This project was developed with AI assistance for educational purposes.
