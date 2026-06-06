/*
FROM
SELECT
ORDER BY
LIMIT
*/

-- You should use the aliased column name in the order by clause as the select clause is executed before the order by clause
-- So the aliasing has already taken effect
select country_id, name as country_name from countries.countries order by country_name;

select country_id, name as country_name from countries.countries order by name;