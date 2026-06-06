/*
SELECT column(s)
FROM table
ORDER BY column(s) ASC|DESC
*/

select * from countries.countries order by region_id;

select * from countries.countries order by region_id desc;

select region_id, country_id from countries.countries order by region_id, country_id;

select region_id, country_id from countries.countries order by region_id desc, country_id asc;

select * from countries.countries order by country_code desc; 