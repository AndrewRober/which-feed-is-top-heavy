args <- commandArgs(trailingOnly = TRUE)
descriptor <- if (length(args)) args[[1]] else
  "https://andrewrober.github.io/which-feed-is-top-heavy/follower-cutoff-package/datapackage.json"

data <- frictionless::read_resource(frictionless::read_package(descriptor), "follower-concentration")
key <- data[c("platform", "cutoff", "leading_rows")]
stopifnot(!anyNA(key), !anyDuplicated(key), nrow(readr::problems(data)) == 0)
stopifnot(
  all(data$leading_followers >= 0),
  all(data$archive_followers > 0),
  all(data$leading_followers == trunc(data$leading_followers)),
  all(data$archive_followers == trunc(data$archive_followers)),
  all(data$archive_followers < 2^53),
  all(abs(data$share - data$leading_followers / data$archive_followers) < 1e-12)
)
top <- data[data$cutoff == "top-1-percent", c("platform", "leading_rows", "archive_rows", "share")]
stopifnot(all(top$leading_rows == ceiling(top$archive_rows / 100)))
top$share_percent <- round(100 * top$share, 1)
print(top[c("platform", "leading_rows", "archive_rows", "share_percent")])
