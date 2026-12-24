/*
In my second scatter plot for my chart analysis, I join two tables. ArcGIS Pro has a tool
for joining two tables, but additionally I wanted to practice SQL for the join I created.
*/

SELECT *
FROM SunflowerstarsSUM AS s
FULL JOIN PurpleUrchins AS p
  ON s.Year = p.Yr;
