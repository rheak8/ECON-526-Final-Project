# Return-to-Office Mandates and GO Transit Ridership: Evidence from Toronto's Major Banks

In fall 2025, four of Canada's big banks told their Toronto employees to come into the office four days a week. I wanted to see if this got more people riding GO Transit, and if it did, how much extra that cost Ontario in transit subsidies.

To answer it I used a synthetic control. I built a "fake GO Transit" out of 8 other Canadian transit agencies that weren't affected by the mandates, and then compared real GO to the fake one after September 2025. I also ran placebo tests, a few robustness checks, a diff-in-diff regression, and the same analysis for the TTC.

Short version of the result: GO ridership went up about 2.7% compared to the fake GO, but that isn't statistically significant, so I can't really say the mandates caused it.

## What's in here

- `analysis/Data-Science.Rmd` is my R code for the whole analysis
- `analysis/Data-Science.html` is the knitted version, with all the output and graphs
- `analysis/make_report_figures.R` redraws the graphs I used in my report
- `data/raw/` has the data exactly as I downloaded it
- `data/clean/` has the cleaned up tables
- `data/readable/` has the 8 files my R code actually uses
- `data/events/` has the dates of the RTO mandates, strikes, new transit lines and World Cup games, with a source link for each one
- `data_cleaning/` has the two Python scripts that turn the raw data into the readable files

## How to run it

1. Install R and RStudio.
2. Install the packages I used by running this in R:
   ```r
   install.packages(c("tidyverse", "quadprog", "rmarkdown"))
   ```
3. Open `analysis/Data-Science.Rmd` and click Knit.

That's it. There's nothing random in the code, so you should get the same numbers every time.

If you want to see how the data was cleaned, you can also rerun the cleaning (you need Python with pandas and numpy). From the main folder:

```
python data_cleaning/01_build_clean.py
python data_cleaning/02_make_readable.py
```

This rebuilds `data/clean/` and `data/readable/` from the raw files.

## Where the data comes from

- Transit trips by agency: Statistics Canada, table 23-10-0307-01
- CPI by city: Statistics Canada, table 18-10-0004-01
- Employment by city: Statistics Canada, table 14-10-0459-01
- Gas prices by city: Statistics Canada, table 18-10-0001-01
- Population by city: Statistics Canada, table 17-10-0148-01
- Office occupancy in downtown Toronto: SRRA Occupancy Index
- GO Transit costs and subsidy: Metrolinx 2024-25 Annual Report
- Mandate dates and other events: news articles and official pages (links are in the files)
