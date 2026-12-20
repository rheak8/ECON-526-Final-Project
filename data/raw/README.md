# Raw data

These files are exactly as they were pulled from each source, before any reshaping. The StatCan .txt files are API extracts: each line is one series, and the comma-separated values are monthly or annual observations starting at the date shown.

| File | Source | What it holds | Needed for the bank/GO project? |
|---|---|---|---|
| t23100307.txt | StatCan 23-10-0307-01 | Monthly trips and fare revenue by transit agency, 2023-01 to 2026-09 | **Yes, core outcome** |
| cpi_gas.txt | StatCan 18-10-0004 (CPI) and 18-10-0001 (gas prices) | Monthly CPI and gas prices by city, 2017 to 2026 | Yes (for real dollars) |
| lfs.txt | StatCan 14-10-0459 | Monthly LFS employment and unemployment by city (3-month moving average, seasonally adjusted) | Yes (control) |
| pop_nat.txt | StatCan 17-10-0148 | Annual population by city, 2017 to 2025 | Optional (per-resident cost) |
| census_fed.txt | 2021 Census, 98-10-0448 | Federal public-administration jobs by city | Only for the Ottawa/federal version |
| tbs_region.txt | Treasury Board | Federal public service headcount by region, 2017 to 2026 | Only for the Ottawa/federal version |
| octranspo.csv | OC Transpo performance measures (downloaded by me) | OC Transpo monthly ridership, 2019 to 2022 | Only for the Ottawa/federal version |

The hand-collected event files are in `data/events/`. The national transit totals (23-10-0251) are inside `pop_nat.txt`. `data_cleaning/01_build_clean.py` turns these files into `data/clean/`.
