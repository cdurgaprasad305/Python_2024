/*
SELECT DISTINCT column(s) FROM table
*/

select region_id from countries.countries;

select distinct region_id from countries.countries;

select distinct region_id, name from countries.countries;

select distinct region_id, sub_region_id from countries.countries;

select distinct * from countries.countries;