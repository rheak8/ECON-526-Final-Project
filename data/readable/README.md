# Data for the RTO and transit project

Every file opens in Excel. The values are exactly as published. The only changes are readable column names and removing the empty duplicate rows the download left in file 1.

| # | File | What it is | Why you need it |
|---|---|---|---|
| 1 | transit_trips_and_fare_revenue_by_agency_monthly | Monthly trips and fare revenue (excluding subsidies) for 18 Canadian transit agencies, Jan 2023 to Sep 2026. StatCan table 23-10-0307. Units are thousands. | **Your outcome.** GO (Metrolinx) and TTC are in Toronto; the other agencies are possible comparisons. |
| 2 | cpi_by_city_monthly | Consumer Price Index by city (2002 = 100) | Converts dollars to real dollars |
| 3 | employment_by_city_monthly | Labour Force Survey employment and unemployment by city | A control for local economic conditions |
| 4 | population_by_city_annual | Population by city, 2017 to 2025 | Lets you express costs per resident |
| 5 | gas_prices_by_city_monthly | Regular gas price by city | Optional control (gas prices push people toward transit) |
| 6 | rto_mandate_dates | Dates of the bank, Ontario government and federal RTO mandates, with sources | **Your treatment** |
| 7 | other_events_that_affect_ridership | New transit lines, strikes, a lockout, and World Cup matches, with sources | Other things that changed ridership at the same time (confounders) |
| 8 | toronto_downtown_office_occupancy_srra | SRRA Occupancy Index: the share of downtown Toronto office workers in the office compared with the pre-COVID normal. Twice-monthly editions, Apr 2025 to Feb 2026, typed from SRRA's public page. | Shows whether the mandates actually got people into offices (your "first stage") |

Gaps to know about in file 1: TTC revenue is suppressed by StatCan, STM (Montreal) stops after Dec 2024, Calgary is missing some 2025 months, and Winnipeg, Laval and Moncton only start in Jan 2026.

File 8: editions from before Apr 2025, from Dec 15 2025 to Jan 15 2026, and after Feb 2026 were not visible on SRRA's public page. The page says the method detail is available from SRRA on request.
