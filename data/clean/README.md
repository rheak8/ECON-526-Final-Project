# Cleaned data

Made from `data/raw/` by `data_cleaning/01_build_clean.py`. One tidy CSV per source table.

| File | Built from | Notes |
|---|---|---|
| transit_agency_monthly_statcan_23100307.csv | t23100307.txt | Trips and fare revenue by agency and month. Each agency is repeated under every city with blank values (a side effect of the reshape), so keep only rows with numbers; `02_make_readable.py` does this. TTC revenue is suppressed by StatCan. STM ends 2024-12. Calgary is missing 7 months. |
| cpi_monthly_statcan_18100004.csv | cpi_gas.txt | All-items CPI for 12 cities plus Canada (and three Canada-wide transport sub-indexes). |
| gas_prices_monthly_statcan_18100001.csv | cpi_gas.txt | Regular self-serve gas, cents per litre. |
| lfs_cma_monthly_3mma_sa_statcan_14100459.csv | lfs.txt | Employment (thousands) and unemployment rate by city. |
| population_cma_annual_statcan_17100148.csv | pop_nat.txt | July 1 population, 2017 to 2025. |
| urban_transit_national_monthly_statcan_23100251.csv | pop_nat.txt | National and Quebec + Ontario transit totals; background only. |
| federal_exposure_cma.csv | census_fed.txt, tbs_region.txt, lfs.txt | Federal share of employment by city. Earlier Ottawa version only. |
| federal_public_service_by_region_tbs.csv | tbs_region.txt | Earlier Ottawa version only. |
| octranspo_ridership_monthly_2019_2022.csv | octranspo.csv | Earlier Ottawa version only. |
| octranspo_ridership_2023_2026_from_reports.csv | Typed by hand from news and committee reports (URL on each row) | Earlier Ottawa version only; not made by the script. |
