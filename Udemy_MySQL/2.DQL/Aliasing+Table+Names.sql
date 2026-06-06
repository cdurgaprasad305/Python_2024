-- Qualifying the column references
select countries.countries.country_id, countries.countries.name from countries.countries;

-- Aliasing the table as t1
-- Qualifying the tables with the alias
select t1.country_id, t1.name from countries.countries as t1;

-- You can alias the table without the schema qualification if you are on the current schema context
use countries;
select t1.country_id, t1.name from countries t1;

-- You must consider the order of execution
-- The SQL engine executes the FROM clause before the SELECT clause so the "countries" reference is no longer recognized
use countries;
select countries.country_id, countries.name from countries t1;