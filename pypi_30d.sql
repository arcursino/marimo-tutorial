-- 30-day PyPI downloads, daily
-- Changes from the first version:
--   * English column names (international audience)
--   * Python version reduced to major.minor (3.11 instead of 3.11.4)
--   * Rows without Python version removed
SELECT
  DATE(timestamp) AS date,
  file.project AS package,
  country_code AS country,
  REGEXP_EXTRACT(details.python, r'^[0-9]+\.[0-9]+') AS python_version,
  COUNT(*) AS downloads
FROM
  `bigquery-public-data.pypi.file_downloads`
WHERE
  timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 30 DAY)
  AND file.project IN ('marimo', 'pandas', 'polars', 'jupyter')
  AND details.python IS NOT NULL
GROUP BY
  date, package, country, python_version
ORDER BY
  date DESC, downloads DESC;
