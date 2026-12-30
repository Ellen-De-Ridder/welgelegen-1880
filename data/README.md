# Data

Built with Python 3.12. Packages are listed in requirements.txt.

| File | Contents / function |
|---|---|
| beschrijvingen.pdf | Scan of the 1880 catalogue |
| catalog.csv | My own dataset of the 183 works in the catalogue, made by hand (separator: semicolon) |
| collection.csv | Rijksmuseum export of 2020. Too large for GitHub, so not included. Source: https://github.com/Rijksmuseum/rijksmuseum.github.io/releases/download/1.0.0/202001-rma-csv-collection.zip |
| Comparing_data.ipynb | Cleans, matches, fetches and compares the data |
| fetch_rijksmuseum.py | Functions that fetch current data from the Rijksmuseum (written with AI) |
| catalog_matched.csv | Result of matching catalog.csv with collection.csv |
| rijks_data.csv | Current Rijksmuseum data for 174 works, fetched on 19 December 2026 |

To repeat the steps: download collection.csv, put it in this folder and run Comparing_data.ipynb from top to bottom.