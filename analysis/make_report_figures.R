# Makes the figures used in the PDF report, saved to analysis/figures/.
# It first runs all the code in Data-Science.Rmd, then redraws the key plots with report styling.
# Run from the analysis/ folder:   Rscript make_report_figures.R
suppressPackageStartupMessages({library(tidyverse);library(lubridate);library(quadprog)})
dir.create("figures", showWarnings = FALSE)
fig_dir <- normalizePath("figures")
code <- knitr::purl("Data-Science.Rmd", output = tempfile(fileext = ".R"), quiet = TRUE)
owd <- setwd("../data/readable")
pdf(NULL)                      # the Rmd's own plots are not needed here
source(code)
dev.off()
blue <- "#257de0"; orange <- "#f47230"; grey <- "grey70"
th <- theme_minimal(base_size = 11) + theme(panel.grid.minor = element_blank(), legend.position = "top",
  plot.title = element_blank(), axis.title = element_text(size = 10))
mand <- geom_vline(xintercept = as.Date("2025-09-01"), linetype = "dashed", colour = "grey30")
sv <- function(p, f, w = 6.5, h = 3.6) ggsave(file.path(fig_dir, f), p, width = w, height = h, dpi = 300, bg = "white")

# Fig 1: indexed trips, GO vs donors (to May 2026)
idx <- transit_data_monthly %>% filter(agency %in% c(treated_unit, donors)) %>%
  mutate(date = ym(month)) %>% filter(date <= as.Date("2026-05-01")) %>%
  group_by(agency) %>% mutate(index = 100 * trips_thousands / mean(trips_thousands[year(date) == 2024])) %>% ungroup() %>%
  mutate(grp = if_else(agency == treated_unit, "GO Transit (Metrolinx)", "Donor agencies"))
p1 <- ggplot(idx, aes(date, index, group = agency, colour = grp)) +
  geom_line(data = ~filter(.x, grp != "GO Transit (Metrolinx)"), linewidth = 0.5) +
  geom_line(data = ~filter(.x, grp == "GO Transit (Metrolinx)"), linewidth = 1) +
  annotate("rect", xmin = as.Date("2023-01-01"), xmax = as.Date("2023-12-31"), ymin = -Inf, ymax = Inf, alpha = 0.08) +
  annotate("text", x = as.Date("2023-07-01"), y = 135, label = "excluded from\nmain pre-period", size = 3, colour = "grey30") +
  mand + scale_colour_manual(values = c("GO Transit (Metrolinx)" = blue, "Donor agencies" = grey)) +
  labs(x = NULL, y = "Trips (2024 average = 100)", colour = NULL) + th
sv(p1, "fig1_raw_index.png")

# Fig 2: actual vs synthetic (a) and gap (b)
p2a <- sc_results %>% select(date, actual, synthetic) %>%
  pivot_longer(-date) %>% mutate(name = recode(name, actual = "GO Transit (actual)", synthetic = "Synthetic GO")) %>%
  ggplot(aes(date, exp(value) / 1000, colour = name, linetype = name)) + geom_line(linewidth = 0.9) + mand +
  scale_colour_manual(values = c(blue, orange)) + scale_linetype_manual(values = c("solid", "dashed")) +
  labs(x = NULL, y = "Trips per month (millions)", colour = NULL, linetype = NULL) + th
sv(p2a, "fig2a_synthetic_control.png", h = 3.2)
p2b <- ggplot(sc_results, aes(date, gap, fill = factor(post))) + geom_col(width = 25) + geom_hline(yintercept = 0) + mand +
  scale_fill_manual(values = c("0" = grey, "1" = blue), labels = c("Pre-period", "Post-period")) +
  labs(x = NULL, y = "Gap (log points)", fill = NULL) + th
sv(p2b, "fig2b_gap.png", h = 3.0)

# Fig 3: placebo gaps
p3 <- placebo_gaps %>% mutate(grp = if_else(unit == treated_unit, "GO Transit", "Placebo (donor treated)")) %>%
  ggplot(aes(date, gap, group = unit, colour = grp)) +
  geom_line(data = ~filter(.x, grp != "GO Transit"), linewidth = 0.5) +
  geom_line(data = ~filter(.x, grp == "GO Transit"), linewidth = 1.1) +
  geom_hline(yintercept = 0) + mand +
  scale_colour_manual(values = c("GO Transit" = blue, "Placebo (donor treated)" = grey)) +
  labs(x = NULL, y = "Gap (log points)", colour = NULL) + th
sv(p3, "fig3_placebos.png")

# A1: office occupancy
occ <- read_csv("8_toronto_downtown_office_occupancy_srra.csv", show_col_types = FALSE) %>% mutate(d = ymd(edition_date))
pA1 <- ggplot(occ, aes(d, avg_weekly_occupancy_pct)) + geom_line(colour = blue, linewidth = 0.9) + geom_point(colour = blue, size = 2) +
  geom_vline(xintercept = as.Date("2025-09-15"), linetype = "dashed", colour = "grey30") +
  labs(x = NULL, y = "Office occupancy (% of pre-COVID)") + th
sv(pA1, "figA1_office_occupancy.png", h = 3.0)

# A2: TTC actual vs synthetic
pA2 <- ttc_results %>% select(date, actual, synthetic) %>% pivot_longer(-date) %>%
  mutate(name = recode(name, actual = "TTC (actual)", synthetic = "Synthetic TTC")) %>%
  ggplot(aes(date, exp(value) / 1000, colour = name, linetype = name)) + geom_line(linewidth = 0.9) + mand +
  geom_vline(xintercept = as.Date(c("2025-12-01", "2026-02-01")), linetype = "dotted") +
  scale_colour_manual(values = c(orange, blue)) + scale_linetype_manual(values = c("dashed", "solid")) +
  labs(x = NULL, y = "Trips per month (millions)", colour = NULL, linetype = NULL) + th
sv(pA2, "figA2_ttc_synthetic.png", h = 3.2)

# A3: in-time placebo gap
pA3 <- fake_gap %>% ggplot(aes(date, gap, fill = factor(post))) + geom_col(width = 25) + geom_hline(yintercept = 0) +
  geom_vline(xintercept = as.Date("2024-09-01"), linetype = "dashed", colour = "grey30") +
  scale_fill_manual(values = c("FALSE" = grey, "TRUE" = orange), labels = c("Fake pre-period", "Fake post-period")) +
  labs(x = NULL, y = "Gap (log points)", fill = NULL) + th
sv(pA3, "figA3_intime_placebo.png", h = 3.0)

setwd(owd)
cat("Figures saved to", fig_dir, "\n")
