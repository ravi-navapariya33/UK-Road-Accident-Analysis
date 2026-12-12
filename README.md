# UK Road Accident Analysis | Python, SQL & Power BI

## Objective
Analyze police-reported personal injury road collisions in Great Britain using official Department for Transport STATS19 data. Explore collision severity, monthly trends, casualties, weather, road surface and urban/rural patterns.

## Status
Python and SQL implementation and Power BI build documentation are provided. Official data download, execution, numerical findings and the actual PBIX dashboard are pending. This is a newly developed portfolio project, not a recovered original dashboard.

## Data
[Official DfT road safety open data](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data). Select final validated collision data for 2024–2025 if available, or another clearly documented period. The analysis uses the dates present in the supplied file; it does not enforce a particular year. See [data instructions](data/README.md).

## Run locally
```bash
python -m pip install -r requirements.txt
# Download the collision CSV from the official source and save as data/raw/collisions.csv
python src/analysis.py
```
Alternatively use data/download_data.py with the official direct CSV URL.

## Deliverables
- [Data cleaning](src/data_cleaning.py) and [analysis pipeline](src/analysis.py)
- [Jupyter notebook](notebooks/Road_Accident_Analysis.ipynb)
- [SQL queries](sql/analysis.sql)
- [Power BI DAX measures](powerbi/DAX_Measures.md) and [dashboard setup](powerbi/Dashboard_Setup.md)
- [Business questions and limitations](docs/Business_Insights.md)

Running the pipeline creates a cleaned CSV, SQLite database, severity and monthly summary CSVs and two charts in outputs/. Use the SQLite database to run the SQL queries and the cleaned CSV to build the Power BI dashboard.

## Interpretation
Collision counts are not exposure-adjusted risk estimates. Fatal collisions are not counts of fatalities. Vehicle and casualty-level questions require separate STATS19 tables. No numerical findings are claimed until execution.

**Portfolio owner:** Ravi Navapariya
