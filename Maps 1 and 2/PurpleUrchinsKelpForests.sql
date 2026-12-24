/* 
As an exercise, I am going to share what I typed into the ArcGIS Pro SQL editor and 
additionally draft a SQL query that would result in the result if the table I was 
pulling data from was a table in a traditional relational database.
*/

/* 
Selecting all rows where SiteName is VanDamme State Park (Select by Attribute)
Select by Attribute SQL Editor: SiteName = 'Van Damme State Park'
*/
SELECT * 
FROM Urchins_2003_2022
WHERE SiteName = 'Van Damme State Park'
ORDER BY "Year" ASC; -- Year field needs to be handled with "" since it is additionally a SQL function

/* 
When making new feature layer, only include rows with OBJECTID of 9 or 140 
This new feature layer will be named PurpleUrchinsPerMeterSquared (Make Feature Layer)
Make Feature Layer SQL Editor: OBJECTID = 9 Or OBJECTID = 140
*/
SELECT OBJECTID, SiteName, "Year", Purple_UrchinDensity_m2_mean, Lat, Lon
FROM Urchins_2003_2022
WHERE OBJECTID = 9 OR OBJECTID = 140;

/* 
When labeling, label using the Purple_UrchinDensity_m2_mean value for OBJECTID 9 
if 2008 or OBJECTID 140 if 2016 (Label)
Label SQL Editor: OBJECTID = 9 | OBJECTID = 140 (depending on which year labeling for)

This is paired with a Python script to shorten the label result to only showing three decimal points
*/
-- 2008 Map labeling
SELECT Purple_UrchinDensity_m2_mean
FROM PurpleUrchinsPerMeterSquared
WHERE OBJECTID = 9;

-- 2016 Map labeling
SELECT Purple_UrchinDensity_m2_mean
FROM PurpleUrchinsPerMeterSquared
WHERE OBJECTID = 140;