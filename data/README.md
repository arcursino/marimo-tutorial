# Data

Save the BigQuery exports here (gzip keeps them small; pandas reads .csv.gz directly):

| File | Query | Columns |
| --- | --- | --- |
| `pypi_30d.csv.gz` | `queries/pypi_30d.sql` | date, package, country, python_version, downloads |
| `pypi_1y.csv.gz` | `queries/pypi_1y.sql` | month, package, operating_system, downloads |
| `ames_housing.csv` | (source) | see Ames Housing documentation |

Keep each file well under 50 MB so it can live in the repo
(one `git clone` = everything, works offline).
