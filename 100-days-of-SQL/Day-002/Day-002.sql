
-- 100 DAYS OF SQL
-- DAY 02: FILTERING AND LOGICAL OPERATORS
-- PostgreSQL 19


CREATE TABLE IF NOT EXISTS employees_day02 (
    employee_id INT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    salary NUMERIC(10,2),
    city VARCHAR(100),
    experience INT,
    manager_id INT
);

INSERT INTO employees_day02
    (employee_id, name, department, salary, city, experience, manager_id)
VALUES
    (1, 'Amit', 'Engineering', 85000, 'Pune', 5, 10),
    (2, 'Priya', 'Data Science', 95000, 'Mumbai', 7, 10),
    (3, 'Rahul', 'Engineering', 65000, 'Pune', 3, 11),
    (4, 'Sneha', 'HR', 55000, 'Bangalore', 4, 12),
    (5, 'Neha', 'Data Science', 78000, 'Pune', 6, 10),
    (6, 'Arjun', 'Finance', 72000, 'Mumbai', 5, 12),
    (7, 'Karan', 'Engineering', 45000, 'Delhi', 2, 11),
    (8, 'Meera', 'HR', 62000, 'Pune', 8, 12),
    (9, 'Rohan', 'Finance', 88000, 'Bangalore', 9, 10),
    (10, 'Ananya', 'Data Science', 105000, 'Mumbai', 10, NULL),
    (11, 'Vikram', 'Engineering', 92000, 'Delhi', 12, NULL),
    (12, 'Isha', 'HR', 68000, 'Mumbai', 6, NULL),
    (13, 'Dev', 'Marketing', 58000, 'Pune', 3, 12),
    (14, 'Pooja', 'Marketing', 75000, 'Delhi', 5, 10),
    (15, 'Nikhil', 'Finance',  NULL, 'Pune', 4, 12);

select * from employees_day02
ORDER BY employee_id;

-- 1. Find employees working in the Engineering department.
SELECT name
from employees_day02
where department = 'Engineering';

-- 2. Find employees earning more than ₹75,000.
SELECT name
from employees_day02
where salary > 75000;

-- 3. Find employees located in Pune or Delhi.
select name
from employees_day02
where city IN ('Pune', 'Delhi');

-- 4. Find employees whose salary is between ₹60,000 and ₹90,000.
select name
from employees_day02
where salary BETWEEN 60000 AND 90000;

-- 5. Find employees who do not belong to the HR department.
SELECT name
from employees_day02
where department NOT IN ('HR');

-- 6. Find Engineering employees earning more than ₹70,000.
SELECT name
from employees_day02
where department = 'Engineering' AND salary > 70000;

-- 7. Find employees working in Data Science, Finance or Marketing.
SELECT name
from employees_day02
where department IN ('Data Science','Finance','Marketing');

-- 8. Find employees whose names start with A.
SELECT name
from employees_day02
where name LIKE 'A%';

-- 9. Find employees whose names contain the letter a, regardless of case.
SELECT *
from employees_day02
where name ILIKE '%a%';

-- 10. Find employees whose salary is NULL.
SELECT *
from employees_day02
where salary IS NULL;

-- 11. Find employees whose manager_id is not NULL.
SELECT *
from employees_day02
where manager_id IS NOT NULL;

-- 12. Find employees who are either:
-- - In Engineering with salary above ₹80,000, OR
-- - In Data Science with salary above ₹90,000.
SELECT * 
from employees_day02
WHERE (department = 'Engineering' AND salary > 80000) 
OR (department = 'Data Science' AND salary > 90000);

-- 13. Find employees who are not in Pune or Mumbai and earn more than ₹60,000.
SELECT * 
from employees_day02
WHERE city NOT IN ('Pune', 'Mumbai') AND salary > 60000;

-- 14. Categorize employees into:
-- - Senior: experience greater than or equal to 8 years.
-- - Mid-level: experience between 4 and 7 years.
-- - Junior: experience below 4 years.
SELECT name,                                    
       experience,
       CASE
           WHEN experience >= 8 THEN 'Senior'
           WHEN experience BETWEEN 4 AND 7 THEN 'Mid-level'
           WHEN experience < 4 THEN 'Junior'
        END AS Experience_category
from employees_day02;

-- 15. Find employees whose salary is above ₹70,000, but exclude employees from Finance and Engineering. Sort the results by salary descending.
SELECT *
from employees_day02
WHERE (salary > 70000) AND (department NOT IN ('Engineering', 'Finance'));

-- 16. Find employees in Engineering or Finance whose salary is greater than ₹70,000.
SELECT * from employees_day02
WHERE (department = 'Finance' or department = 'Engineering')
AND salary > 70000;

-- 17. Find employees whose names do not contain the letter a, regardless of case.
SELECT * from employees_day02
WHERE name NOT ILIKE '%a%';

-- 18. Categorize salaries:
--    - Above ₹90,000 → High
--    - ₹60,000–₹90,000 → Medium
--    - Below ₹60,000 → Low
--    - Missing salary → Unknown

SELECT name,                                   
       salary,
       CASE                 
            WHEN salary > 90000 THEN 'High'
            WHEN salary BETWEEN 60000 AND 90000 THEN 'Medium'
            WHEN salary < 60000 THEN 'Low'
            ELSE 'Unknown'
        END AS salary_category
From employees_day02;