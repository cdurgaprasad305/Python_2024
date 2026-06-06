use countries; -- countries database/scheme will be active and simply 
 -- we can give table anme not requrie schema.table

select * from countries.countries;
desc countries.countries;
select * from countries.regions;
select * from countries.sub_regions;
describe countries.sub_regions;
/*
# Field, Type, Null, Key, Default, Extra
'ID', 'int', 'YES', '', NULL, ''
'NAME', 'varchar(255)', 'YES', '', NULL, ''
*/

-- Query to get only 10th Row
select * from countries
limit 9,1;
-- Output:'10', 'Argentina', 'Argentine', 'ARG', 'AR', 'Buenos Aires', '44780677', '2780400', '10', '10'

-- Query to get alternate records
select * from countries.countries
where COUNTRY_ID % 2 = 0;


ALTER TABLE countries
ADD CONSTRAINT UQ_countries_code UNIQUE (country_code);

-- Display Same  column Two times 
select *,ID from 
countries.regions; 
/*
# ID, NAME, ID
'50', 'Africa', '50'
'10', 'America', '10'
'30', 'Asia', '30'
'20', 'Europe', '20'
'40', 'Oceania', '40' */


select ID as "Sub Region ID",
NAME Region_Name -- Using " or ' quote we can supress underscore in column names 
from countries.sub_regions
limit 5;

/*
IN COLUMN alis keyword 'as' is not mandaotry 

# Sub Region ID, Region_Name
'10', 'Latin America and the Caribbean'
'20', 'Polynesia'
'30', 'Southern Asia'
'40', 'Northern Africa'
'50', 'Micronesia'
*/

-- All are same Query
select id, name from countries.regions;
select countries.regions.id, countries.regions.NAME from countries.regions;
select cr.id, cr.NAME from countries.regions  as cr;

-- using distinct column
select distinct region_id as `Unique Region ID`
from countries.countries
order by `Unique Region ID`; -- Use backticks (`) or the column alias without quotes

/*
# Unique Region ID
'10'
'20'
'30'
'40'
'50'
*/
-- 23 ordering Rows 24 Limiting Rows
select * from countries.countries
order by POPULATION desc, AREA_KM2
limit 1,1; -- Second Higest Population

select * from countries.countries
order by POPULATION desc, AREA_KM2
limit 5; -- Top 5 Higest Population

-- 25 Order of Execution
select Name as 'Regions Name'  from regions order by Name;
select Name as 'Regions Name'  from regions order by 'Regions Name'; -- sorting will not happend on alies column names

-- 26 Syntax Difference across Database 
/*
Microsoft T-SQL
SELECT TOP N COLUMNS FROM TABLE

Postgre SQL 
select column from table LIMIT N 

Oracle 
SELECT * from table_name FETCH first N ROWS ONLY
*/

-- Assignment 
select upper (Name) as 'Regions Names'from  regions; 
-- Note we have to provdie column name allieas other wise it will consider upper (Name) as column name
/*
# Regions Names
'AMERICA'
'EUROPE'
'ASIA'
'OCEANIA'
'AFRICA'
*/
select lower (Name) as 'Regions Names'from  regions;

-- -----------------------------------------------------------------------------------
SELECT * FROM employees
WHERE salary IN (
    -- Outer SELECT: Wraps the LIMIT subquery, creating a derived table (T).
    -- This bypasses MySQL's IN/LIMIT restriction.
    SELECT T.salary 
    FROM (
        -- Inner Subquery: Finds the 3 highest distinct salary amounts.
        SELECT DISTINCT salary 
        FROM employees 
        ORDER BY salary DESC 
        LIMIT 3
    ) AS T -- Alias 'T' is REQUIRED for a derived table in MySQL.
)
ORDER BY salary DESC;
/*

# employee_id, first_name, last_name, department, salary
'1', 'Alice', 'Smith', 'Executive', '120000.00'
'10', 'Jack', 'Bauer', 'IT', '120000.00'
'2', 'Bob', 'Johnson', 'Sales', '95000.00'
'3', 'Charlie', 'Brown', 'IT', '90000.00'
'4', 'Diana', 'Prince', 'IT', '90000.00'
*/

-- 27, 28, 29, 30, 31, 32 Data types 

/*
1. Numeric Types
These are used for numbers, whether they are whole numbers, decimals, or floating-point values.

Type	Description	Common Use Case
INT	A standard, whole number (integer).	employee_id, age, counts.
DECIMAL(P, S)	A fixed-point number, precise for calculations. P is the total number of digits (precision), 
and S is the number of digits after the decimal point (scale).	salary (like in your table), price, tax_rate. Always use this for currency.

FLOAT / DOUBLE	Floating-point numbers, used for scientific or non-critical calculations where precision isn't paramount.	
GPS coordinates, scientific measurements.

TINYINT	A very small integer, often used to store boolean values (0 for false, 1 for true).	Flags like is_active or is_subscribed.

2. String (Text) Types
These are used for text, characters, and any data that doesn't need mathematical operations.

VARCHAR(size)	Variable-length string. Stores only the necessary amount of space but requires
 you to define a maximum size. Most common type for general text.	first_name, last_name, 
 department (like in your table), street addresses.
CHAR(size)	Fixed-length string. Always reserves the maximum space defined, even if the content is shorter.
Short codes, country codes (e.g., 'US', 'GB'), or anything with a constant length.
    
TEXT	Used for storing large blocks of text (up to 65,535 characters).

3. Date and Time Types
These are specifically for storing moments in time or periods.

DATE	Stores the date only (YYYY-MM-DD).	Date of birth, hire date.
TIME	Stores the time only (HH:MM:SS).	Business opening hours.
DATETIME	Stores both date and time (YYYY-MM-DD HH:MM:SS).	Start and end times for events.
TIMESTAMP	Stores date and time, often used for tracking when a row was created or last updated, 
as it automatically updates.	last_updated_at fields.



*/

describe employees;
/*
# Field, Type, Null, Key, Default, Extra
'employee_id', 'int', 'NO', 'PRI', NULL, 'auto_increment'
'first_name', 'varchar(50)', 'NO', '', NULL, ''
'last_name', 'varchar(50)', 'NO', '', NULL, ''
'department', 'varchar(50)', 'NO', '', NULL, ''
'salary', 'decimal(10,2)', 'NO', '', NULL, ''

*/

-- 33, 34 Selection, Creating and Droping Tables 
/*
SQL Script to create and populate the 'employees' table.
This table includes duplicate salaries for testing top-N queries.


-- 1. DROP the table if it exists to allow the script to be run multiple times
DROP TABLE IF EXISTS employees;


-- 2. CREATE the table structure
CREATE TABLE employees (
    -- Primary Key: Unique identifier for each employee
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    
    -- Employee Details
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    
    -- Department and Salary 
    department VARCHAR(50) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL
);


-- 3. INSERT sample data (10 records)
INSERT INTO employees (first_name, last_name, department, salary) VALUES
('Alice', 'Smith', 'Executive', 120000.00), -- Top 1 (Distinct)
('Bob', 'Johnson', 'Sales', 95000.00),     -- Top 2 (Distinct)
('Charlie', 'Brown', 'IT', 90000.00),      -- Top 3 (Distinct)
('Diana', 'Prince', 'IT', 90000.00),       -- Shares Top 3 salary
*/

DROP TABLE IF exists XXX;
/* It removes the entire XXX table definition and all the data it contains from the database.
This action is irreversible. */

-- 35 Create and Drop Schema 
/*
In MySQL, the terms Schema and Database are synonyms—they refer to the same container that holds your 
tables,  views, stored procedures, etc. 
-- Use either keyword:
CREATE DATABASE payroll_system;
-- OR
CREATE SCHEMA payroll_system;

*/
create schema temp_schema; -- It will create a temp_schema
use temp_schema;

create table temp_schema.table_1(name varchar(220),id int(3));
describe table_1; -- It will show the table structure

CREATE DATABASE payroll_system; -- It will create a datbase/schema
DROP DATABASE IF EXISTS payroll_system; -- It will remove the database/schema

-- 36 Inserting Rows 
use countries;
select * from employees;
insert into employees -- if you are connected to corrected schema no need to append schema name with table name
(employee_id, first_name,last_name, department,salary)
values (13,'Durga',null,'QA',100000);

-- 37 Inserting Multiple Rows 

insert into employees
(employee_id, first_name,last_name, department,salary)
values
(14,'Ravi','Prasad','QA',100000),
(15,'Uday','Kiran','Mgr',100000),
(16,'Shyam','Kumar','HR',100000);

/*
insert into schema_name.table_name_1
select * from table_name 
Here column should be identical 
*/

-- 38 Create Table OR CTAS (CTAS stands for Create Table As Select)
/*
Create table scheme_name.table_name_1 as
select * from schema_name.table_name;

Create table scheme_name.table_name_1 as
select col_1, col_2 from schema_name.table_name
to create only specific column as tables 

*/

-- 39 Truncate a Table 
/*
truncate table table_name
in truncate table we have table structure 
*/ 


-- 40 Alter Table 
/*
alter table schema_name.table_name
add column col_add int;

-- Multiple column adding
alter table schema_name.table_name
add column col_add2 int,
add column col_add3 varchar(30),
add column col_add4 date;

-- Multiple column dropping
alter table schema_name.table_name
drop column col_add2,
drop column col_add3,
drop column col_add4;

ALTER TABLE employees
MODIFY COLUMN first_name VARCHAR(100) NOT NULL;

ALTER TABLE employees
CHANGE COLUMN first_name employee_first_name VARCHAR(50) NOT NULL; -- Rename the column  

ALTER TABLE employees
rename COLUMN first_name to employee_first_name; -- Rename the column 

--Rename the Table 
alter table schema_name.table_name rename schema_name.new_table_name 

*/

-- In DDL commands we use the TABLE keyword, and in DML commands we don’t.

/* * * * *  DDL Command * * * * * 
CREATE TABLE employees (...);
ALTER TABLE employees ADD COLUMN salary DECIMAL(10,2);
DROP TABLE employees;
TRUNCATE TABLE employees;
RENAME TABLE employees TO staff;
*/

/* * * * *  DML Command * * * * * 
SELECT * FROM employees;
INSERT INTO employees (name, salary) VALUES ('John', 50000);
UPDATE employees SET salary = 60000 WHERE name = 'John';
DELETE FROM employees WHERE salary < 30000;
*/


-- 41 Updating and Deleting Rows 

update schema_name.table_name
set col_name = 'Ravi Kumar'
where salary = 1000; -- It will update all the rows whose salary =1000

update schema_name.table_name
set col_name = 'Bob'; -- It will update all the records in the table, if we are not provide the where condition 


-- 42 Constraint in SQL, 43 Not NULL Constraint
create table table_name(column_name_1 int NOT NULL, column_name_2 varchar(30));

-- 44 Unique Constraint 45 Default Constraint 
/*
Unique Constraint will allow multiple NULL values 
If we add NOT NULL Constraint, then NULL valus are not accepted 
*/

create table schema_name.table_name
(col_1 integer default 10, col_2 varchar(20) default 'India');
-- if we are not provide any value to columns, it will take the default value 

-- 46 Check Constraint 
/*
CREATE TABLE schema_name.table_name (column1 data_type CHECK (EXPRESSION));
ALTER TABLE schema_name.table_name MODIFY COLUMN column1 data_type CHECK (expression);
*/
-- Ex:
create table schema_name.table_name(col_1 integer check (col_1 > 10), col_2 varchar(225));
insert into schema_name.table_name values (12,'test1');
insert into schema_name.table_name values (2,'test1'); -- It will raise the error 

-- 47 Dropping the NOT NULL and default constraint 

create table schema_name.table_name
(col_1 integer not null, col_2 integer default 10);

describe schema_name.table_name;

alter table schema_name.table_name
modify column col_1 integer; -- It will remove Not NULL value 

alter table schema_name.table_name
modify column col_2 integer; -- It will remove default value 10

-- 48 Dropping the Unique and Check Constraints 
/*
alter table schema.table
drop constraint [constrint_name]
*/

create table schema_name.table_name
(col_1 integer unique, col_2 integer check(col_2 > 10));

alter table schema_name.table_name
drop constraint col_1;

show create table schema_name.table_name; -- this command will show the name of constraint check


-- 49 Selection Overview 50 Normalization 
use countries;
show create table countries.employees;
/* # Table, Create Table
'employees', 'CREATE TABLE `employees` 
(\n  `employee_id` int NOT NULL AUTO_INCREMENT,
\n  `first_name` varchar(50) NOT NULL,
\n  `last_name` varchar(50) NOT NULL,
\n  `department` varchar(50) NOT NULL,
\n  `salary` decimal(10,2) NOT NULL,
\n  PRIMARY KEY (`employee_id`)
\n) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci'
 */
 
 describe countries.employees;
/*
# Field, Type, Null, Key, Default, Extra
'employee_id', 'int', 'NO', 'PRI', NULL, 'auto_increment'
'first_name', 'varchar(50)', 'NO', '', NULL, ''
'last_name', 'varchar(50)', 'NO', '', NULL, ''
'department', 'varchar(50)', 'NO', '', NULL, ''
'salary', 'decimal(10,2)', 'NO', '', NULL, ''
*/


-- 51 Types of Relationship 52, 53 Primary Key and Foreign Key 
/*
CREATE TABLE schema_name.table_name
(column1 datatype,
  ...,
   ...,
  columnN datatype,
  PRIMARY KEY (column));

ALTER TABLE schema_name.table_name
ADD PRIMARY KEY (column);

*/

/*
CREATE TABLE Schema_name.table_name
( column1 datatype,
   .....,
 columnN datatype,
FOREIGN KEY (column) REFERENCES PK_TABLE(PK),);

ALTER TABLE schema_name.table_name 
ADD FOREIGN KEY (column) REFERENCES pk_table(pk)
*/

create table schema_name.table_name(
col_1 integer,
col_2 varchar(20), 
primary key (col_1));

create table schema_name.table_name (
col_1 varchar(10),
col_2 integer,
foreign key (col_2) references schema_name.table_name(col_1));


-- 54 Entity Relationship ER Diagram 
-- 55 Tidying Up Our Schemas
-- 56 Syntax Difference Across Databases 
-- 57 HR Schema 58 Customer Orders Schema 
-- 59 60 61 Assignment 1,2,3
-- 62 Section  Overeview 63 Introduction to the Where Clause 

/* select columns from schema_name.table_name where condition; */
select * from schema_name.table_name WHERE job = 'Manager'; 
select * from schema_name.table_name WHERE job = 'Manager' and Salary > 10000;

-- 64 comparison operators and the where clause 
select * from countries.countries where name = 'brazil';

SELECT employee_id, first_name, hire_date
FROM countries.employees
WHERE hire_date BETWEEN '2024-10-01' AND '2024-10-31';
 
SELECT employee_id, first_name, hire_date
FROM employees
WHERE hire_date >= '2024-10-01'
AND hire_date < '2024-11-01'; -- Records stop right before November 1st 

 -- 66 Arithemetic Operators, Expressions and Order of SQL Execution 
 /* Order of execution 

FROM 
WHERE
SELECT
ORDER BY
LIMIT 
*/ 

SELECT 
orde_id, product_id,
unit_price * 1.2 as corrected_unit_price,
quantity,
((unit_price * 1.2 * quantity) - 5) as line_item_amount
from
customer_order.order_items
where ((unit_price * 1.2 * quantity) - 5) >200;

 
 -- 67 Logical Operator 
select * from hr.emp
where (sal >= 2500) and (sal <= 5000) and job = 'manager';

select * from hr.emp
where sal between 1000 and 2500;  

select * from hr.employees
where sal in (800,1250);

select * from hr.employees
where sal not in (800,1250);

use countries;

-- 68 Like Opertors 
select Name from countries
where name like 'a%'
limit 3;

/* # Name
'Afghanistan'
'Albania'
'Algeria' */

select Name from countries
where name like '%british%';
/*
# Name
'British Indian Ocean Territory'
'Virgin Islands (British)'
*/

select Name from countries
where name like '% %'
limit 5;

/*
'American Samoa'
'Antigua and Barbuda'
'Bolivia (Plurinational State of)'
'Bonaire, Sint Eustatius and Saba'
'Bosnia and Herzegovina'
*/

select Name from countries
where name like '%%'
limit 5;
/*
# Name
'Afghanistan'
'Albania'
'Algeria'
'American Samoa'
'Andorra'
*/

-- Alternate Records selection 
select COUNTRY_ID, Name from countries.countries
where country_id % 2 = 0
order by COUNTRY_ID
limit 5;
/*
# COUNTRY_ID, NAME
'2', 'Albania'
'4', 'American Samoa'
'6', 'Angola'
'8', 'Antarctica'
'10', 'Argentina'

*/
 


SELECT * FROM INFORMATION_SCHEMA.USER_PRIVILEGES;
SHOW GRANTS;
show databases;

/*
# Database
'countries'
'information_schema'
'mysql'
'payroll_system'
'performance_schema'
'sys'
'temp_schema'
*/

SELECT * FROM INFORMATION_SCHEMA.tables;
select * from host_summary;
/*
# host, statements, statement_latency, statement_avg_latency, table_scans, file_ios, file_io_latency, current_connections, total_connections, unique_users, current_memory, total_memory_allocated
'localhost', '11902', '20.06 s', '1.69 ms', '1698', '430', '351.99 ms', '3', '26', '2', '10.10 MiB', '2.51 GiB'
*/

SELECT * FROM INFORMATION_SCHEMA.views;

SELECT * FROM INFORMATION_SCHEMA.tables where table_schema = 'countries';
/*
# TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME, TABLE_TYPE, ENGINE, VERSION, ROW_FORMAT, TABLE_ROWS, AVG_ROW_LENGTH, DATA_LENGTH, MAX_DATA_LENGTH, INDEX_LENGTH, DATA_FREE, AUTO_INCREMENT, CREATE_TIME, UPDATE_TIME, CHECK_TIME, TABLE_COLLATION, CHECKSUM, CREATE_OPTIONS, TABLE_COMMENT
'def', 'countries', 'countries', 'BASE TABLE', 'InnoDB', '10', 'Dynamic', '249', '197', '49152', '0', '0', '0', NULL, '2025-10-02 15:37:28', '2025-10-02 13:38:35', NULL, 'utf8mb4_0900_ai_ci', NULL, '', ''
'def', 'countries', 'employees', 'BASE TABLE', 'InnoDB', '10', 'Dynamic', '15', '1092', '16384', '0', '0', '0', '17', '2025-10-03 12:48:08', '2025-10-04 00:46:24', NULL, 'utf8mb4_0900_ai_ci', NULL, '', ''
'def', 'countries', 'regions', 'BASE TABLE', 'InnoDB', '10', 'Dynamic', '5', '3276', '16384', '0', '0', '0', NULL, '2025-10-02 13:40:43', '2025-10-02 14:14:05', NULL, 'utf8mb4_0900_ai_ci', NULL, '', ''
'def', 'countries', 'sub_regions', 'BASE TABLE', 'InnoDB', '10', 'Dynamic', '17', '963', '16384', '0', '0', '0', NULL, '2025-10-02 14:14:43', '2025-10-02 14:14:59', NULL, 'utf8mb4_0900_ai_ci', NULL, '', ''
*/

SELECT * FROM INFORMATION_SCHEMA.table_constraints;

SELECT * FROM INFORMATION_SCHEMA.table_constraints
where table_schema = 'countries' and
table_name = 'countries';
/*
# CONSTRAINT_CATALOG, CONSTRAINT_SCHEMA, CONSTRAINT_NAME, TABLE_SCHEMA, TABLE_NAME, CONSTRAINT_TYPE, ENFORCED
'def', 'countries', 'UQ_countries_code', 'countries', 'countries', 'UNIQUE', 'YES'
*/

-- 75 Information Schema Demo 
-- Workbench Preferences -> SQL Editor -> Show Metadata Internal Schema (Check) and Show Scehma Contents in Schema Tree (Check)
 
 -- 76 String Functions 
select concat("Hello" " Mysql");
/*
# concat("Hello" " Mysql")
'Hello Mysql'
*/

select name, country_code, concat(name,' - ',country_code) from countries
limit 5;

/*
# name, country_code, concat(name,' - ',country_code)
'Afghanistan', 'AFG', 'Afghanistan - AFG'
'Albania', 'ALB', 'Albania - ALB'
'Algeria', 'DZA', 'Algeria - DZA'
'American Samoa', 'ASM', 'American Samoa - ASM'
'Andorra', 'AND', 'Andorra - AND'
*/

select concat(name,' - ',country_code) from countries limit 5;

-- 78 String Function Upper(), Lower()
select name, upper(name), lower(name) from countries limit 5;
/*
# name, upper(name), lower(name)
'Afghanistan', 'AFGHANISTAN', 'afghanistan'
'Albania', 'ALBANIA', 'albania'
'Algeria', 'ALGERIA', 'algeria'
'American Samoa', 'AMERICAN SAMOA', 'american samoa'
'Andorra', 'ANDORRA', 'andorra'
*/

-- 79 SQL Literals
select "Hello"; -- OP 'Hello'
select "Hello MySQL Workbenck"; -- op 'Hello MySQL Workbenck'


-- 80 String Function Length()

select country_code,length(country_code) from countries;

select country_code,length(country_code) from countries
where length(country_code) >2
limit 3;
/*
# country_code, length(country_code)
'ABW', '3'
'AFG', '3'
'AGO', '3'
*/

-- 81 String function Left(), Right()
select name,left(name,3) from countries
limit 3;
/*
# name, left(name,3)
'Afghanistan', 'Afg'
'Albania', 'Alb'
'Algeria', 'Alg'
*/

select name, right(name,3) from countries
limit 3;
/*
# name, right(name,3)
'Afghanistan', 'tan'
'Albania', 'nia'
'Algeria', 'ria'
*/

-- 82 String function substring() adn Mid()

select name, substring(name,3) from countries
limit 3;

/*
# name, substring(name,3)
'Afghanistan', 'ghanistan'
'Albania', 'bania'
'Algeria', 'geria'
*/
select name, substring(name,2,4) from countries
limit 3;

/*
# name, substring(name,2,4)
'Afghanistan', 'fgha'
'Albania', 'lban'
'Algeria', 'lger'
*/

select name, mid(name,2,4) from countries
limit 3;
/*
# name, mid(name,2,4)
'Afghanistan', 'fgha'
'Albania', 'lban'
'Algeria', 'lger'
*/

select name, mid(name,-2,4) from countries
limit 3;
/*
# name, mid(name,-2,4)
'Afghanistan', 'an'
'Albania', 'ia'
'Algeria', 'ia'
*/

-- 83 String Function locate(), it will privodie the positon of the specific string
select name, locate('tan',name)  from countries
limit 3;
/*
# name, locate('tan',name)
'Afghanistan', '9'
'Albania', '0'
'Algeria', '0'
*/

select name, locate('tan',name) as tan from countries
where locate('tan',name)  > 0;
/*
# name, tan
'Afghanistan', '9'
'Bhutan', '4'
'Kazakhstan', '8'
'Kyrgyzstan', '8'
'Mauritania', '6'
'Pakistan', '6'
'Saint Helena, Ascension and Tristan da Cunha', '33'
'Tajikistan', '8'
'Tanzania (United Republic of)', '1'
'Turkmenistan', '10'
'Uzbekistan', '8'
*/

-- 84 Numerical Functions, Roound() and Truncate()
select round(25.4); -- OP 25
select round(25.6);-- OP 26

select truncate(123.4514,2); -- Op 123.45
select truncate(123.4514,0); -- Op 123

-- 85 Numerical Function abs()
-- Removes the Negetive value and prints only positve integers 

-- 86,87,88,89 Date and Time Function
select current_date (); -- '2025-10-11'
select current_time(); -- 19:03:00
select current_timestamp(); -- 2025-10-11 19:02:50
select current_user(); -- root@localhost

SELECT CURDATE(); -- 2025-10-11
SELECT CURRENT_DATE(); -- 2025-10-11
select now(); -- 2025-10-11 19:06:25
select current_timestamp(); -- 2025-10-11 19:11:11
select now(), curdate(), curtime(); 
/* # now(), curdate(), curtime()
'2025-10-11 19:12:07', '2025-10-11', '19:12:07' */

SELECT 
    DATEDIFF(CURDATE(), hire_date) AS total_days
FROM employees;

-- 90 Condition Function case expression 

SELECT 
    first_name,
    salary,
    CASE
        WHEN salary > 100000 THEN 'High'
        WHEN salary > 75000 THEN 'Medium'
        ELSE 'Low' 
    END salary_grade
FROM
    employees limit 5;

/*
# first_name, salary, salary_grade
'Alice', '120000.00', 'High'
'Bob', '95000.00', 'Medium'
'Charlie', '90000.00', 'Medium'
'Diana', '90000.00', 'Medium'
'Ethan', '80000.00', 'Medium'
*/

-- 91 coalesce 
select salary, commission, salary+commission as new_salary from employees
order by new_salary limit 5;
/*
# salary, commission, new_salary
'60000.00', NULL, NULL
'60000.00', NULL, NULL
'12000.00', NULL, NULL
'75000.00', '7500.00', '82500.00'
'75000.00', '7500.00', '82500.00'
*/

select salary, commission, salary+coalesce(commission,0) as new_salary from employees
order by new_salary limit 5;
/*
# salary, commission, new_salary
'12000.00', NULL, '12000.00'
'60000.00', NULL, '60000.00'
'60000.00', NULL, '60000.00'
'75000.00', '7500.00', '82500.00'
'75000.00', '7500.00', '82500.00'
*/

-- 92 Using Expressions in Clauses 
-- 99 Aggregate functions
/*
| Function    | Description                                    | Example                              |
| ----------- | ---------------------------------------------- | ------------------------------------ |
| **COUNT()** | Counts the number of rows (or non-NULL values) | `SELECT COUNT(*) FROM employees;`    |
| **SUM()**   | Adds up all numeric values                     | `SELECT SUM(salary) FROM employees;` |
| **AVG()**   | Calculates the average (mean) value            | `SELECT AVG(salary) FROM employees;` |
| **MIN()**   | Returns the smallest value                     | `SELECT MIN(salary) FROM employees;` |
| **MAX()**   | Returns the largest value                      | `SELECT MAX(salary) FROM employees;` |
*/

SELECT COUNT(*) FROM employees; -- 15
SELECT SUM(salary) FROM employees; -- 1277000.00
SELECT AVG(salary) FROM employees; -- 85133.333333
SELECT MIN(salary) FROM employees; -- 12000.00
SELECT MAX(salary) FROM employees; -- 120000.00

SELECT 
    department,
    COUNT(*) AS total_employees,
    AVG(salary) AS avg_salary,
    MAX(salary) AS highest_salary
FROM employees
GROUP BY department;

/*
# department, total_employees, avg_salary, highest_salary
'Executive', '1', '120000.000000', '120000.00'
'Sales', '2', '87500.000000', '95000.00'
'IT', '4', '78000.000000', '120000.00'
'HR', '3', '83333.333333', '100000.00'
'Marketing', '2', '60000.000000', '60000.00'
'QA', '2', '100000.000000', '100000.00'
'Mgr', '1', '100000.000000', '100000.00'
*/


-- count only total NULL in commission 

-- 100 Overview of Group by Clause 
SELECT 
    department,
    COUNT(*) AS total_employees
FROM employees
GROUP BY department;
/*
# department, total_employees
'Executive', '1'
'Sales', '2'
'IT', '4'
'HR', '3'
'Marketing', '2'
'QA', '2'
'Mgr', '1'
*/
SELECT 
    department,
    AVG(salary) AS avg_salary
FROM employees
GROUP BY department;
/*
# department, avg_salary
'Executive', '120000.000000'
'Sales', '87500.000000'
'IT', '78000.000000'
'HR', '83333.333333'
'Marketing', '60000.000000'
'QA', '100000.000000'
'Mgr', '100000.000000'
*/

SELECT 
    department,
    SUM(commission) AS total_commission
FROM employees
GROUP BY department;
/*
# department, total_commission
'Executive', '12000.00'
'Sales', '17500.00'
'IT', '30000.00'
'HR', '25000.00'
'Marketing', NULL
'QA', '20000.00'
'Mgr', '10000.00'
*/

SELECT 
    department,
    COUNT(*) AS total_employees
FROM employees
GROUP BY department
HAVING COUNT(*) > 3;
/*
# department, total_employees
'IT', '4'
*/

SELECT department, COUNT(*) AS total_employees
FROM employees
GROUP BY 1;
/*
# department, total_employees
'Executive', '1'
'Sales', '2'
'IT', '4'
'HR', '3'
'Marketing', '2'
'QA', '2'
'Mgr', '1'
*/

SELECT Dept, salary, COUNT(*) 
FROM employees
GROUP BY 1, 2;
/*
# department, salary, COUNT(*)
'Executive', '120000.00', '1'
'Sales', '95000.00', '1'
'IT', '90000.00', '2'
'Sales', '80000.00', '1'
'HR', '75000.00', '2'
'Marketing', '60000.00', '2'
'IT', '120000.00', '1'
'IT', '12000.00', '1'
'QA', '100000.00', '2'
'Mgr', '100000.00', '1'
'HR', '100000.00', '1'
*/

-- 103 Group By Experssion 
-- 104 Having Clause 

select job, avg(salary)
from employees
where job <> 'clerk'
group by job
having avg(salary) > 2000;

-- 111 Joining Table overview
-- A LEFT JOIN returns all rows from the left table and the matching rows from the right table.
-- If there’s no match, the result shows NULL for the right table’s columns.

/*
Syntax for joining the table:
select
left_table.columns,
right_table.column 
from left_table
[inner | left | right] join 
right_table 
on left_table.column = right_table.column 
*/


select * from hr.emp;
select * from hr.dept;

-- default join
select *
from hr.emp
join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- inner join (default)
select
	*
from hr.emp
inner join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- left join
select
	*
from hr.emp
left join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- right join
select
	*
from hr.emp
right join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- prefixing table reference with column selections
select
	hr.emp.*,
	hr.dept.*
from hr.emp
right join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- aliasing column names
select
	hr.emp.e_name as emp_name,
    hr.emp.sal as salary,
    hr.dept.d_name as department,
    hr.dept.loc as location
from hr.emp
right join hr.dept
on hr.emp.dept_no = hr.dept.dept_id;

-- aliasing table names
select
	t1.e_name as emp_name,
    t1.sal as salary,
    t2.d_name as department,
    t2.loc as location
from hr.emp as t1
right join hr.dept as t2
on t1.dept_no = t2.dept_id;

select * from countries.countries;
select * from countries.regions;
select * from countries.sub_regions;

-- left join countries and regions
-- will return an error due to ambiguous column reference
select
	name,
	population,
	area_km2,
	region_id,
	sub_region_id,
	id,
	name
from countries.countries
left join countries.regions
on countries.countries.region_id = countries.regions.id;

-- aliasing tables
select
	t1.name,
	t1.population,
	t1.area_km2,
	t1.region_id,
	t1.sub_region_id,
	t2.id,
	t2.name
from countries.countries as t1
left join countries.regions as t2
on t1.region_id = t2.regions.id;

-- adding another left join with the sub_regions table
select
	t1.name,
	t1.population,
	t1.area_km2,
	t1.region_id,
	t1.sub_region_id,
	t2.id,
	t2.name,
	t3.id,
	t3.name
from countries.countries as t1
left join countries.regions as t2
on t1.region_id = t2.id
left join countries.sub_regions as t3
on t1.sub_region_id = t3.id;

-- removing id columns
select
	t1.name as country,
	t1.population,
	t1.area_km2,
	t2.name as region,
	t3.name as sub_region
from countries.countries as t1
left join countries.regions as t2
on t1.region_id = t2.id
left join countries.sub_regions as t3
on t1.sub_region_id = t3.id;

-- aliasing columns
select
	t1.name as country,
    t1.population,
    t1.area_km2,
    t2.name as region,
    t3.name as sub_region
from countries.countries as t1
left join countries.regions as t2
on t1.region_id = t2.id
left join countries.sub_regions as t3
on t1.sub_region_id = t3.id
where t1.population > 100000000;

-- 115 Union and Unionall
/*
UNION: The UNION operator is used to combine the result-set of two or 
more SELECT queries.

UNION ALL: The UNION operator selects distinct values by default. 
UNION ALL allows duplicate values.

Syntax:
SELECT column(s) FROM table1
UNION
SELECT column(s) FROM table2
*/

-- union
select * from hr.emp
union
select * from hr.emp;

-- union all
select * from hr.emp
union all
select * from hr.emp;

-- union where both queries have no duplicate records
select * from hr.emp where dept_no=20
union
select * from hr.emp where dept_no=10;

-- union all where both queries have no duplicate records
select * from hr.emp where dept_no=20
union all
select * from hr.emp where dept_no=10;

-- union where both queries have some duplicate records for dept_no 20
select * from hr.emp where dept_no=20
union
select * from hr.emp where dept_no in (10,20);

-- union all where both queries have some duplicate records for dept_no 20
select * from hr.emp where dept_no=20
union all
select * from hr.emp where dept_no in (10,20);

-- both queries should return the same number of columns
select emp_no, sal from hr.emp where dept_no=20
union
select emp_no from hr.emp where dept_no in (10,20);

-- 116 Intersect and Except 
/*
The EXCEPT operator in MySQL is used to return the rows from the first
SELECT query that are not present in the results of the second SELECT query.

Syntax:
SELECT column(s) FROM table1
INTERSECT | EXCEPT
SELECT column(s) FROM table2
*/
/*
select * from hr.emp
intersect
select * from hr.emp;


select * from hr.emp
except
select * from hr.emp;


select * from hr.emp where dept_no=10
intersect
select * from hr.emp where dept_no=20;


select * from hr.emp where dept_no=10
except
select * from hr.emp where dept_no=20;
*/
-- 118 Emulating Full OuterJoin
-- creating dept_2 table
create table hr.dept_2 as 
select * from hr.dept where dept_id <> 10;

-- selecing records from dept_2 and emp
select * from hr.dept_2;
select * from hr.emp;

-- full outer join using left join, right join and union
select * from hr.emp as t1
left join hr.dept_2 as t2
on t1.dept_no = t2.dept_id
union
select * from hr.emp as t1
right join hr.dept_2 as t2
on t1.dept_no = t2.dept_id;

-- dropping dept_2 table
drop table hr.dept_2;

-- 120 Order of SQL execution 
SELECT 
    *
FROM hr.emp
JOIN hr.dept 
ON hr.emp.dept_no = hr.dept.dept_id
WHERE hr.emp.sal > 2000
ORDER BY sal DESC;

-- 121 Aliasing Columns and SQL Execution Order 

SELECT *
FROM hr.emp;

-- simple where clause
SELECT e_name, sal
FROM hr.emp
WHERE sal > 2000;


-- using pre-aliased column reference in WHERE clause
SELECT e_name, sal as salary
FROM hr.emp
WHERE sal > 2000;

-- using aliased column reference in WHERE clause is NOT allowed
SELECT e_name, sal as salary
FROM hr.emp
WHERE salary > 2000;


-- using aliased column reference in ORDER BY clause
SELECT e_name, sal as salary
FROM hr.emp
WHERE sal > 2000
ORDER BY salary DESC;


-- using pre-aliased column reference in ORDER BY clause IS also allowed
SELECT e_name, sal as salary 
FROM hr.emp
WHERE sal > 2000
ORDER BY sal DESC;


-- using pre-aliased column reference in GROUP BY clause
SELECT e_name as emp_name, sum(sal) as salary
FROM hr.emp
GROUP BY e_name;


-- using aliased column reference in GROUP BY clause IS allowed
SELECT e_name as emp_name, sum(sal) as salary
FROM hr.emp
GROUP BY emp_name;


-- My advice is to follow the SQL order of Execution
-- use pre-aliased reference for all clauses executed before the SELECT clause
-- use aliased reference for all clauses executed after the SELECT clause
SELECT e_name as emp_name, sum(sal) as salary
FROM hr.emp
GROUP BY e_name
ORDER BY emp_name;

-- 123 Subqueries 
SELECT  * FROM COUNTRIES.COUNTRIES
WHERE POPULATION = (SELECT MAX(POPULATION) FROM COUNTRIES.COUNTRIES);
/*
# COUNTRY_ID, NAME, NATIONALITY, COUNTRY_CODE, ISO_ALPHA2, CAPITAL, POPULATION, AREA_KM2, REGION_ID, SUB_REGION_ID
'45', 'China', 'Chinese', 'CHN', 'CN', 'Beijing', '1433783686', '9706961', '30', '60'
*/



-- What is the difference between below two sql queries 
SELECT  * FROM COUNTRIES.COUNTRIES
WHERE POPULATION = (SELECT MAX(POPULATION) FROM COUNTRIES.COUNTRIES);
-- and
SELECT  * FROM COUNTRIES.COUNTRIES
order by POPULATION desc
limit 1;
-- If we have max population in two or more countries, 1 sub query will return all 
-- records that satisfy the condition 
-- Where as order by Limit 1 will only fetch 1 records

-- 2nd Higest salary
select * from employees
where salary = (select max(salary) from employees);

SELECT salary FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 2;
/* 2nd higest salary amount
# salary
'100000.00'
*/

SELECT MAX(salary) 
FROM employees
WHERE salary < (SELECT MAX(salary) 
FROM employees);

/* 2nd higest salary amount
# salary
'100000.00'
*/

-- For the above we can use where condition to get the employee details
select * from employees where salary = 
(SELECT MAX(salary) 
FROM employees
WHERE salary < (SELECT MAX(salary) 
FROM employees));

/*
# employee_id, first_name, last_name, department, salary, commission
'12', 'Durga', 'Chinthala', 'QA', '100000.00', '10000.00'
'14', 'Ravi', 'Prasad', 'QA', '100000.00', '10000.00'
'15', 'Uday', 'Kiran', 'Mgr', '100000.00', '10000.00'
'16', 'Shyam', 'Kumar', 'HR', '100000.00', '10000.00'
*/


-- Assign query result to a variable 
SET @a = (
    SELECT MAX(salary)
    FROM employees
    WHERE salary < (
        SELECT MAX(salary)
        FROM employees));

SELECT @a AS second_highest_salary;

/*
🧠 Explanation:
The first query uses SET to assign the result to a variable @a.
The second query selects that variable.
*/
SET @a = NULL; -- release the value of 'a' variable

-- 124 SubQuery Demo

SELECT * FROM hr.emp;

-- redudnant subquery
SELECT sq1.* FROM
    (SELECT * FROM hr.emp) as sq1;

-- the outer query will only recognised aliased column names from the subquery
SELECT sq1.emp_name, sq1.salary
FROM
    (SELECT e_name as emp_name, sal as salary
	FROM hr.emp
	WHERE sal > 2000) as sq1;

-- subquery returning scalar value
SELECT * FROM hr.emp
WHERE sal = (SELECT MAX(SAL) FROM HR.EMP);


-- subquery used with IN operator
SELECT * FROM hr.emp
WHERE dept_no in (select dept_no from hr.emp where job = 'CLERK');


-- subquery with HAVING clause
SELECT JOB, SUM(SAL)
FROM hr.emp
GROUP BY JOB
HAVING JOB IN (SELECT JOB FROM HR.EMP WHERE DEPT_NO = 10);


-- subquery in SELECT clause
SELECT e_name, sal,
    (SELECT SUM(SAL) FROM HR.EMP) as max_sal
FROM hr.emp;


-- using subqueries in expressions
SELECT e_name, sal,
    sal / (SELECT SUM(SAL) FROM HR.EMP) * 100 as pct_of_total_sal
FROM hr.emp;


-- this subquery is invalid
SELECT * FROM COUNTRIES.COUNTRIES
WHERE POPULATION = (SELECT POPULATION, NAME FROM COUNTRIES.COUNTRIES);


-- this subquery is valid
SELECT * FROM COUNTRIES.COUNTRIES
WHERE POPULATION = (SELECT MAX(POPULATION) FROM COUNTRIES.COUNTRIES);


SELECT 
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS rowid,
    employee_id, first_name, salary
FROM employees;

-- To get alternate records we have to create one temp table and
-- follow below process 
create table countries.temp_emp as 
SELECT 
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS rowid,
    employee_id, first_name, salary
FROM employees;

select * from countries.temp_emp 
where rowid %2=0;
/*
# rowid, employee_id, first_name, salary
'2', '10', 'Jack', '120000.00'
'4', '14', 'Ravi', '100000.00'
'6', '16', 'Shyam', '100000.00'
'8', '3', 'Charlie', '90000.00'
'10', '5', 'Ethan', '80000.00'
'12', '7', 'George', '75000.00'
'14', '9', 'Ivy', '60000.00'
*/

-- -------------------------------------------------------
SELECT 
    ROW_NUMBER() OVER (order by first_name) as row_id,
    employee_id, first_name, salary
FROM employees;
-- -------------------------------------------------------


-- 125 Self Join

SELECT * FROM COUNTRIES.COUNTRIES;
SELECT SUB_REGION_ID, SUM(POPULATION) AS SUB_REGION_POPULATION FROM COUNTRIES.COUNTRIES GROUP BY SUB_REGION_ID;

-- self join
SELECT 
    T1.NAME AS COUNTRY,
    T1.SUB_REGION_ID,
    T1.POPULATION AS COUNTRY_POPULATION,
    T2.SUB_REGION_POPULATION
FROM COUNTRIES.COUNTRIES AS T1
JOIN (SELECT SUB_REGION_ID, SUM(POPULATION) AS SUB_REGION_POPULATION FROM COUNTRIES.COUNTRIES GROUP BY SUB_REGION_ID) AS T2
ON T1.SUB_REGION_ID = T2.SUB_REGION_ID;

-- 127 Views Demo 
-- create view
CREATE VIEW countries.population AS
SELECT 
	t1.name as country,
	t4.region_name,
	t5.sub_region_name,
	t1.population as country_population,
	t2.region_population,
	t3.sub_region_population
FROM COUNTRIES.COUNTRIES as t1
JOIN (SELECT REGION_ID, SUM(POPULATION) as region_population FROM COUNTRIES.COUNTRIES GROUP BY REGION_ID) as t2
ON t1.sub_region_id = t2.region_id
JOIN (SELECT SUB_REGION_ID, SUM(POPULATION) as sub_region_population FROM COUNTRIES.COUNTRIES GROUP BY SUB_REGION_ID) as t3
ON t1.sub_region_id = t3.sub_region_id
JOIN (SELECT id, name AS region_name  FROM COUNTRIES.REGIONS) as t4
ON t1.region_id = t4.id
JOIN (SELECT id, name AS sub_region_name  FROM COUNTRIES.SUB_REGIONS) as t5
ON t1.sub_region_id = t5.id;

-- query the view
select * from countries.population;


-- information schema
select * from information_schema.views where table_schema = 'COUNTRIES';


-- update view
CREATE OR REPLACE VIEW countries.population AS
SELECT 
	t1.name as country,
	t4.region_name as region,
	t5.sub_region_name as sub_region,
	t1.population as country_population,
	t2.region_population,
	t3.sub_region_population
FROM COUNTRIES.COUNTRIES as t1
JOIN (SELECT REGION_ID, SUM(POPULATION) as region_population FROM COUNTRIES.COUNTRIES GROUP BY REGION_ID) as t2
ON t1.sub_region_id = t2.region_id
JOIN (SELECT SUB_REGION_ID, SUM(POPULATION) as sub_region_population FROM COUNTRIES.COUNTRIES GROUP BY SUB_REGION_ID) as t3
ON t1.sub_region_id = t3.sub_region_id
JOIN (SELECT id, name AS region_name  FROM COUNTRIES.REGIONS) as t4
ON t1.region_id = t4.id
JOIN (SELECT id, name AS sub_region_name  FROM COUNTRIES.SUB_REGIONS) as t5
ON t1.sub_region_id = t5.id;

-- drop view
DROP VIEW countries.population;


-- 128 Assignment 1
-- part 1
SELECT * FROM countries.countries
WHERE population > (SELECT AVG(population) FROM countries.countries);

-- part 2
CREATE VIEW countries.vw_above_avg_population AS
SELECT * FROM countries.countries
WHERE population > (SELECT AVG(population) FROM countries.countries);

SELECT * FROM countries.vw_above_avg_population;

 -- part 3
 DROP VIEW countries.vw_above_avg_population;

-- 128 Assignment 2
SELECT 	t2.name as region_name,
	sum(t1.population) as region_population
FROM countries.countries as t1
LEFT JOIN countries.regions as t2
ON t1.region_id = t2.id
GROUP BY t2.name
ORDER BY region_population DESC;

-- 128 Assignment 3
SELECT t2.full_name, t1.total_orders
FROM 
(SELECT customer_id, count(*) as total_orders
FROM customer_orders.orders
WHERE order_status = 'COMPLETE'
GROUP BY customer_id) as t1
LEFT JOIN customer_orders.customers as t2
ON t1.customer_id = t2.customer_id
ORDER BY total_orders DESC
LIMIT 10;

-- 128 Assignment 4

-- step 1: data exploration
select * from customer_orders.order_items;
select * from customer_orders.orders;
select * from customer_orders.products;

-- step 2: join order_items, orders and products tables 
SELECT 
    t1.order_id,
    t1.quantity,
    t2.order_status,
    t2.order_datetime,
    t3.product_name
FROM customer_orders.order_items as t1
LEFT JOIN customer_orders.orders as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.products as t3
ON t1.product_id = t3.product_id;

-- step 3: extract the year from order_datetime
SELECT 
    t1.order_id,
    t1.quantity,
    t2.order_status,
    date_format(str_to_date(t2.order_datetime,'%m/%d/%Y %H:%i'), '%Y') as order_year,
    t3.product_name
FROM customer_orders.order_items as t1
LEFT JOIN customer_orders.orders as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.products as t3
ON t1.product_id = t3.product_id;

-- step 4: filtering to return records for COMPLETE orders only
SELECT 
    t1.order_id, t1.quantity, t2.order_status,
    date_format(str_to_date(t2.order_datetime,'%m/%d/%Y %H:%i'), '%Y') as order_year,
    t3.product_name
FROM customer_orders.order_items as t1
LEFT JOIN customer_orders.orders as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.products as t3
ON t1.product_id = t3.product_id
WHERE t2.order_status = 'COMPLETE';

-- step 5: group and aggregate subquery
SELECT sq1.product_name, sq1.order_year,
sum(sq1.quantity) as units_sold
FROM
(SELECT 
    t1.order_id,
    t1.quantity,
    t2.order_status,
    date_format(str_to_date(t2.order_datetime,'%m/%d/%Y %H:%i'), '%Y') as order_year,
    t3.product_name
FROM customer_orders.order_items as t1
LEFT JOIN customer_orders.orders as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.products as t3
ON t1.product_id = t3.product_id
WHERE t2.order_status = 'COMPLETE') as sq1
GROUP BY
sq1.product_name, sq1.order_year;


-- step 6: create the view
CREATE VIEW customer_orders.vw_product_sales AS
SELECT sq1.product_name, sq1.order_year,
sum(sq1.quantity) as units_sold
FROM
(SELECT 
    t1.order_id,
    t1.quantity,
    t2.order_status,
    date_format(str_to_date(t2.order_datetime,'%m/%d/%Y %H:%i'), '%Y') as order_year,
    t3.product_name
FROM customer_orders.order_items as t1
LEFT JOIN customer_orders.orders as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.products as t3
ON t1.product_id = t3.product_id
WHERE t2.order_status = 'COMPLETE') as sq1
GROUP BY
sq1.product_name, sq1.order_year;

select * from customer_orders.vw_product_sales;

-- 128 Assignment 5

-- step 1: data exploration
select * from customer_orders.order_items;
select * from customer_orders.orders;
select * from customer_orders.stores;

-- step 2: join order_items, orders and stores tables 
SELECT 
  t3.store_name, date_format(str_to_date(t1.order_datetime,'%m/%d/%Y %H:%i'), '%Y-%m') as month_year,
	t1.order_status,
	t2.quantity * t2.unit_price as line_item_amount
FROM customer_orders.orders as t1
LEFT JOIN customer_orders.order_items as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.stores as t3
ON t1.store_id = t3.store_id;


-- step 3: group and aggregate subquery
SELECT
	sq1.store_name, sq1.month_year, sq1.order_status,
    sum(sq1.line_item_amount) as sales_amount
FROM
(SELECT 
    t3.store_name,
    date_format(str_to_date(t1.order_datetime,'%m/%d/%Y %H:%i'), '%Y-%m') as month_year,
	t1.order_status,
	t2.quantity * t2.unit_price as line_item_amount
FROM customer_orders.orders as t1
LEFT JOIN customer_orders.order_items as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.stores as t3
ON t1.store_id = t3.store_id) sq1
GROUP BY sq1.store_name, sq1.month_year, sq1.order_status;


-- step 4: create the view
CREATE VIEW customer_orders.vw_store_sales AS
SELECT
	sq1.store_name, sq1.month_year, sq1.order_status,
    sum(sq1.line_item_amount) as sales_amount
FROM
(SELECT 
    t3.store_name,
    date_format(str_to_date(t1.order_datetime,'%m/%d/%Y %H:%i'), '%Y-%m') as month_year,
	t1.order_status, t2.quantity * t2.unit_price as line_item_amount
FROM customer_orders.orders as t1
LEFT JOIN customer_orders.order_items as t2
ON t1.order_id = t2.order_id
LEFT JOIN customer_orders.stores as t3
ON t1.store_id = t3.store_id) sq1
GROUP BY sq1.store_name, sq1.month_year, sq1.order_status;


select * from customer_orders.vw_store_sales;

-- 134 Create a New User Account 

-- creating a new user
CREATE USER 'user1'@'localhost' IDENTIFIED BY 'p@ssword';
-- dropping the user
DROP USER ‘user1’@’localhost’;


-- 135 Grant and Revoke Demo


-- creating a new table in countries schema
create table countries.test (col1 int);

-- dropping the test table
-- drop countries.test (col1 int);

/*
GRANT privileges ON object TO user;

REVOKE privileges ON object FROM user;
*/

-- granting the user select privileges
grant select on countries.* to 'user1'@'localhost';

-- user1 can use this to test select access
select * from countries.test;

-- granting user1 select and create privileges
grant select, create on countries.* to 'user1'@'localhost';

-- testing create privileges for user1
create table countries.test (col1 int);

-- revoking create privileges to user1
revoke create on countries.* from 'user1'@'localhost';

-- revoking all privileges to user1
-- revoke all on countries.* from 'user1'@'localhost';

-- granting user1 all privileges on a single table
grant all on countries.regions to 'user1'@'localhost';

-- revoking user1 all privileges on a single table
-- revoke all on countries.regions from 'user1'@'localhost';

-- 138,139,140 Commit, Rollback, SavePoint
-- root
create schema temp;
create table temp.table1 (name varchar(15), age int);
grant all on temp.* to 'user1'@'localhost';

-- turning off auto commit, only lasts for session
set autocommit=0;
insert into temp.table1 values ('Nirav', 23);
insert into temp.table1 values ('Ankit', 30);
commit;

/*
| Command                        | Purpose                                         |
| ------------------------------ | ----------------------------------------------- |
| `START TRANSACTION` or `BEGIN` | Begins a new transaction                        |
| `COMMIT`                       | Saves all changes made during the transaction   |
| `ROLLBACK`                     | Cancels all changes made during the transaction |
| `SAVEPOINT`                    | Creates a checkpoint within a transaction       |
| `ROLLBACK TO SAVEPOINT`        | Undoes changes up to a specific savepoint       |
| `RELEASE SAVEPOINT`            | Deletes a savepoint marker                      |
*/

START TRANSACTION;

UPDATE accounts SET balance = balance - 5000 WHERE account_id = 101;
UPDATE accounts SET balance = balance + 5000 WHERE account_id = 202;

-- If both updates succeed
COMMIT;

-- If something fails
-- ROLLBACK;
SHOW TABLE STATUS WHERE Name = 'your_table_name';

-- Below is the SQL Query with 
-- START TRANSACTION, COMMIT, ROLLBACK, SAVEPOINT, ROLLBACK TO SAVEPOINT, and RELEASE SAVEPOINT.

CREATE TABLE countries.tcl_accounts (
    account_id INT PRIMARY KEY,
    account_name VARCHAR(50),
    balance DECIMAL(10,2)
) ENGINE = InnoDB;

INSERT INTO countries.tcl_accounts VALUES 
(1, 'Rahul', 10000.00),
(2, 'Sneha', 8000.00),
(3, 'Aman', 12000.00);

select * from tcl_accounts;
/* 
-- START TRANSACTION;
begin;
-- or you can use BEGIN;
UPDATE tcl_accounts SET balance = balance - 2000 WHERE account_id = 1;  -- Rahul withdraws ₹2000
UPDATE tcl_accounts SET balance = balance + 2000 WHERE account_id = 2;  -- Sneha receives ₹2000
SAVEPOINT after_transfer;

UPDATE tcl_accounts SET balance = balance - 5000 WHERE account_id = 3;  -- Aman sends ₹5000
UPDATE tcl_accounts SET balance = balance + 5000 WHERE account_id = 99;  -- Invalid account (error)

ROLLBACK TO after_transfer;
RELEASE SAVEPOINT after_transfer;
COMMIT; 
ROLLBACK; 

SELECT * FROM tcl_accounts;
*/

select Name, Salary, (select name from employees where 
salary = (select min(salary) from employees)) as Min_Salary_Emp
from employees
order by salary 
limit 5;
/* Note: We should have only 1 maching record, more than one query will not execute 
# Name, Salary, Min_Salary_Emp
'Prasad', '12000.00', 'Prasad'
'Solo', '60000.00', 'Prasad'
'Potter', '60000.00', 'Prasad'
'Glen', '75000.00', 'Prasad'
'Kirk', '75000.00', 'Prasad'
*/


SELECT 
    r.NAME AS REGION_NAME,
    COUNT(c.COUNTRY_ID) AS TOTAL_COUNTRIES,
    SUM(c.POPULATION) AS TOTAL_POPULATION
FROM countries c
JOIN regions r 
    ON c.REGION_ID = r.ID
GROUP BY r.NAME
ORDER BY TOTAL_POPULATION DESC;

/*
# REGION_NAME, TOTAL_COUNTRIES, TOTAL_POPULATION
'Asia', '51', '4601371198'
'Africa', '60', '1308067919'
'America', '57', '1014721683'
'Europe', '51', '747205974'
'Oceania', '30', '42133644'
*/


SELECT 
    r.NAME AS REGION_NAME,
    c.SUB_REGION_ID,
    COUNT(c.COUNTRY_ID) AS TOTAL_COUNTRIES,
    SUM(c.POPULATION) AS TOTAL_POPULATION
FROM countries c
JOIN regions r ON c.REGION_ID = r.ID
GROUP BY r.NAME, c.SUB_REGION_ID
ORDER BY r.NAME, c.SUB_REGION_ID;


/*
# REGION_NAME, SUB_REGION_ID, TOTAL_COUNTRIES, TOTAL_POPULATION
'Africa', '40', '7', '241780768'
'Africa', '160', '53', '1066287151'
'America', '10', '52', '648120719'
'America', '80', '5', '366600964'
'Asia', '30', '9', '1918211381'
'Asia', '60', '8', '1672611098'
'Asia', '100', '11', '662011806'
'Asia', '110', '5', '73212100'
'Asia', '170', '18', '275324813'
'Europe', '70', '16', '152446923'
'Europe', '120', '16', '105791728'
'Europe', '140', '10', '293444913'
'Europe', '150', '9', '195522410'
'Oceania', NULL, '1', '1106'
'Oceania', '20', '10', '679839'
'Oceania', '50', '8', '543786'
'Oceania', '90', '6', '29990396'
'Oceania', '130', '5', '10918517'

*/


SELECT
    SUM(CASE WHEN r.NAME = 'Asia' THEN c.POPULATION ELSE 0 END) AS Asia_Population,
    SUM(CASE WHEN r.NAME = 'Europe' THEN c.POPULATION ELSE 0 END) AS Europe_Population,
    SUM(CASE WHEN r.NAME = 'Africa' THEN c.POPULATION ELSE 0 END) AS Africa_Population
FROM countries c
JOIN regions r ON c.REGION_ID = r.ID;

/*
# Asia_Population, Europe_Population, Africa_Population
'4601371198', '747205974', '1308067919'
*/

/*
Why We’re Not Using the PIVOT Keyword in MySQL ?

Because MySQL does not support the PIVOT keyword.
Unlike Microsoft SQL Server or Oracle, MySQL doesn’t have a built-in PIVOT() function for converting rows into columns.
So in MySQL, we achieve pivoting manually — using conditional aggregation (CASE WHEN inside SUM() or COUNT()).
*/
-- * * * * * PROCEDURE * * * * *  
-- STORED PROCEDURE:
/*
A stored procedure is a precompiled block of SQL code (one or more SQL statements) that is stored inside the database and can be executed repeatedly by calling its name.
Think of it as:
“A function inside your database that performs a specific task — like inserting data, updating records, or generating reports.”
*/

-- * * * * * PROCEDURE * * * * *  
-- Step 1: Drop if it exists
-- MySQL does NOT support CREATE OR REPLACE PROCEDURE.
DROP PROCEDURE IF EXISTS GetCountriesByRegion;
DELIMITER $$

-- Step 2: Create it again

CREATE  PROCEDURE GetCountriesByRegion(IN regionId INT)
BEGIN
    SELECT 
        c.COUNTRY_ID,
        c.NAME AS COUNTRY_NAME,
        c.CAPITAL,
        c.POPULATION,
        r.NAME AS REGION_NAME
    FROM countries c
    JOIN regions r ON c.REGION_ID = r.ID
    WHERE c.REGION_ID = regionId
    limit 5;
END $$

DELIMITER ;


-- To check Procedure is created or not 
SHOW PROCEDURE STATUS WHERE Db = 'countries';
/*
# Db, Name, Type, Definer, Modified, Created, Security_type, Comment, character_set_client, collation_connection, Database Collation
'countries', 'GetCountriesByRegion', 'PROCEDURE', 'root@localhost', '2025-10-22 12:57:36', '2025-10-22 12:57:36', 'DEFINER', '', 'utf8mb4', 'utf8mb4_0900_ai_ci', 'utf8mb4_0900_ai_ci'
*/

-- Run it
CALL GetCountriesByRegion(10);

/*
# COUNTRY_ID, COUNTRY_NAME, CAPITAL, POPULATION, REGION_NAME
'7', 'Anguilla', 'The Valley', '14869', 'America'
'9', 'Antigua and Barbuda', 'St. John\'s', '97118', 'America'
'10', 'Argentina', 'Buenos Aires', '44780677', 'America'
'12', 'Aruba', 'Oranjestad', '106314', 'America'
'16', 'Bahamas', 'Nassau', '389482', 'America'
*/



use countries;
show databases; -- or
show schemas; 
show tables;
describe regions


