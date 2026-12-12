# Suggested Power BI measures
Import outputs/collisions_clean.csv and name the table Collisions.
```dax
Total Collisions = DISTINCTCOUNT(Collisions[collision_index])
Total Casualties = SUM(Collisions[number_of_casualties])
Fatal Collisions = CALCULATE([Total Collisions], Collisions[severity] = "Fatal")
Serious Collisions = CALCULATE([Total Collisions], Collisions[severity] = "Serious")
Fatal Collision Share = DIVIDE([Fatal Collisions], [Total Collisions])
```
Fatal collisions are not the same as fatalities. Use casualty-level data for counts of people killed.
