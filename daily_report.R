library(jsonlite)

run_daily_report <- function() {
  df <- read.csv("data/sample_data.csv")

  report <- list(
    total_records = nrow(df),
    failure_rate = mean(df$failure),
    avg_temp = mean(df$temperature)
  )

  write_json(report, "daily_report.json", pretty=TRUE)
}

run_daily_report()