-- 1-year PyPI downloads, monthly, by operating system
SELECT
  DATE_TRUNC(DATE(timestamp), MONTH) AS month,
  file.project AS package,
  details.system.name AS operating_system,
  COUNT(*) AS downloads
FROM
  `bigquery-public-data.pypi.file_downloads`
WHERE
  timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 365 DAY)
  AND file.project IN ('marimo', 'pandas', 'polars', 'jupyter')
GROUP BY
  month, package, operating_system
ORDER BY
  month ASC, downloads DESC;
