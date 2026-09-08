# Does Freight Activity Lead the Economy?

Tests whether trucking/freight shipment activity is a leading indicator for the broader economy, using the Cass Freight Index and the Federal Reserve's Industrial Production Index.

## Finding

Freight shipments and industrial production are clearly correlated (peak correlation ~0.37), but freight does not Granger-cause industrial production at any tested lag (1-6 months, all p-values above 0.05). In plain terms: freight activity moves closely together with the broader economy, but it does not appear to move ahead of it in a statistically meaningful way over this sample. This pushes back somewhat on the common claim that freight/trucking is a reliable early-warning economic indicator - at least in this window, it looks more like a coincident indicator than a leading one.

| Lag (months) | Correlation |
|---|---|
| -6 | -0.096 |
| -3 | 0.092 |
| -1 | 0.303 |
| 0  | 0.365 |
| 1  | 0.335 |
| 3  | 0.314 |
| 6  | 0.213 |

| Lag (months) | Granger F-stat | p-value |
|---|---|---|
| 1 | 0.047 | 0.829 |
| 2 | 1.185 | 0.309 |
| 3 | 0.907 | 0.440 |
| 4 | 0.827 | 0.511 |
| 5 | 0.899 | 0.484 |
| 6 | 0.825 | 0.553 |

![Freight vs Industrial Production](outputs/freight_vs_ip_chart.png)
![Correlation by lag](outputs/correlation_by_lag_chart.png)

## Data

- Cass Freight Index: Shipments (FRGSHPUSM649NCIS), monthly, from FRED. Note: this series is only available from January 2016 onward via FRED, despite being indexed against a January 1990 base value.
- Industrial Production Index (INDPRO), monthly, from FRED
- NBER recession indicator (USREC), monthly, from FRED, shown for context on the time series chart

## How it works

1. fetch_data.py pulls all three series from the FRED API
2. clean.py restricts the sample to dates where freight and industrial production both have data (2016 onward)
3. model.py computes cross-correlation between freight and industrial production at lags from -6 to +6 months, and runs a Granger causality test to check whether freight's past values help predict industrial production beyond what industrial production's own history already explains
4. visualize.py charts freight against industrial production over time, and correlation by lag

## Setup

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Get a free FRED API key and put it in a .env file:

FRED_API_KEY=your_key_here

## Running it

python src/fetch_data.py
python src/clean.py
python src/model.py
python src/visualize.py

## Caveats

The Cass Freight Index is only available on FRED from 2016 onward, which limits the sample to about 10.5 years and only one recession (the brief COVID downturn in 2020). A null result on Granger causality here does not necessarily mean freight is never a leading indicator - it may reflect the short window and the unusual nature of the one recession in the sample, rather than disproving the leading-indicator idea more broadly. A longer historical dataset (e.g. from an alternate source going back to 1990) would be a natural next step to test this more thoroughly.
