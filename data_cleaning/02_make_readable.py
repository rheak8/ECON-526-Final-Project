"""Step 2 of the data cleaning: turn the cleaned StatCan tables (data/clean/) and the
hand-collected event files (data/events/) into the easy-to-read files that the R analysis
uses (data/readable/). Values are not changed; this only renames columns, keeps the
columns the analysis needs, and drops the empty rows left by the StatCan download.

Run from the repository's top folder:   python data_cleaning/02_make_readable.py
"""
import os
import pandas as pd

CLEAN = 'data/clean'
EVENTS = 'data/events'
OUT = 'data/readable'
os.makedirs(OUT, exist_ok=True)

# 1. Transit trips and fare revenue by agency (StatCan 23-10-0307)
#    The cleaned table repeats every agency under every city with blank values,
#    so keep only the rows that actually have a number in them.
t = pd.read_csv(f'{CLEAN}/transit_agency_monthly_statcan_23100307.csv')
t = t.dropna(subset=['passenger_trips_thousand', 'revenue_excl_subsidies_thousand_cad'], how='all')
t = t.rename(columns={'cma': 'city', 'passenger_trips_thousand': 'trips_thousands',
                      'revenue_excl_subsidies_thousand_cad': 'fare_revenue_thousands_cad'})
t = t[['agency', 'city', 'month', 'trips_thousands', 'fare_revenue_thousands_cad']]
t.sort_values(['agency', 'month']).to_csv(f'{OUT}/1_transit_trips_and_fare_revenue_by_agency_monthly.csv', index=False)

# 2. CPI by city (StatCan 18-10-0004), all-items index only
cpi = pd.read_csv(f'{CLEAN}/cpi_monthly_statcan_18100004.csv')
cpi = cpi.rename(columns={'geo': 'city'})[['city', 'month', 'cpi_all_items']]
cpi.to_csv(f'{OUT}/2_cpi_by_city_monthly.csv', index=False)

# 3. Employment and unemployment by city (Labour Force Survey, StatCan 14-10-0459)
lfs = pd.read_csv(f'{CLEAN}/lfs_cma_monthly_3mma_sa_statcan_14100459.csv')
lfs = lfs.rename(columns={'cma': 'city', 'lfs_employment_thousands': 'employment_thousands',
                          'lfs_unemployment_rate': 'unemployment_rate_pct'})
lfs.to_csv(f'{OUT}/3_employment_by_city_monthly.csv', index=False)

# 4. Population by city (StatCan 17-10-0148)
pop = pd.read_csv(f'{CLEAN}/population_cma_annual_statcan_17100148.csv')
pop = pop.rename(columns={'cma': 'city', 'population_july1': 'population'})[['city', 'year', 'population']]
pop.to_csv(f'{OUT}/4_population_by_city_annual.csv', index=False)

# 5. Regular gas prices by city (StatCan 18-10-0001)
gas = pd.read_csv(f'{CLEAN}/gas_prices_monthly_statcan_18100001.csv')
gas = gas.rename(columns={'geo': 'city', 'gas_regular_self_serve_cents_per_litre': 'gas_price_cents_per_litre'})
gas.to_csv(f'{OUT}/5_gas_prices_by_city_monthly.csv', index=False)

# 6. RTO mandate dates (hand-collected, one source URL per row)
pd.read_csv(f'{EVENTS}/rto_mandates.csv').to_csv(f'{OUT}/6_rto_mandate_dates.csv', index=False)

# 7. Other events that affect ridership: strikes, new lines and World Cup matches in one file
ev = pd.read_csv(f'{EVENTS}/transit_disruptions_and_openings.csv').rename(columns={'cma': 'city'})
wc = pd.read_csv(f'{EVENTS}/world_cup_2026_matches.csv')
wc = pd.DataFrame({'city': wc.cma, 'agency': None, 'event_type': 'world_cup_match',
                   'start_date': wc.date, 'end_date': wc.date, 'service_impact': 'demand spike',
                   'description': wc.match + ' (' + wc.venue + ')', 'source_url': wc.source_url})
ev = pd.concat([ev, wc], ignore_index=True).sort_values(['city', 'start_date'], kind='stable')
ev.to_csv(f'{OUT}/7_other_events_that_affect_ridership.csv', index=False)

# 8. Toronto office occupancy (SRRA) was typed by hand from SRRA's web page, so it is
#    stored directly in data/readable/ and is not produced by this script.
print('Wrote readable files 1 to 7 to', OUT)
