-- Run against outputs/road_safety.sqlite after Python analysis.
SELECT COUNT(*) AS collisions, SUM(number_of_casualties) AS casualties FROM collisions;
SELECT severity, COUNT(*) AS collisions, SUM(number_of_casualties) AS casualties FROM collisions GROUP BY severity;
SELECT month, COUNT(*) AS collisions FROM collisions WHERE date IS NOT NULL GROUP BY month ORDER BY month;
SELECT weather_conditions, COUNT(*) AS collisions FROM collisions GROUP BY weather_conditions ORDER BY collisions DESC;
SELECT road_surface_conditions, COUNT(*) AS collisions FROM collisions GROUP BY road_surface_conditions ORDER BY collisions DESC;
SELECT urban_or_rural_area, COUNT(*) AS collisions FROM collisions GROUP BY urban_or_rural_area;
