# Dashboard setup
1. Run the Python pipeline and import outputs/collisions_clean.csv into Power BI Desktop.
2. Set date, numeric and geographic types; use official DfT lookup tables to decode categorical fields.
3. Add the measures in DAX_Measures.md.
4. Create KPI cards for total collisions, casualties and fatal collisions.
5. Add a monthly trend, severity bar chart, weather and road surface breakdowns, and year/severity slicers.
6. If valid latitude and longitude exist, create a collision map; exclude invalid coordinates.
7. Reconcile totals with severity_summary.csv and save as Road_Accident_Dashboard.pbix.
The PBIX is not included; these are build instructions, not a completed dashboard.
