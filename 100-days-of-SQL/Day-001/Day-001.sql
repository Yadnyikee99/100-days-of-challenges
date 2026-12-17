CREATE DATABASE sql_100_days
WITH TEMPLATE template0;

SELECT datname
FROM pg_database
ORDER BY datname;

SELECT current_database();


CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
)


Drop Table departments;

CREATE TABLE  employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(50),
    salary INT,
    city VARCHAR(50)
);

INSERT INTO employees
(employee_id, name, department, salary, city)
VALUES
(1, 'Rahul', 'Engineering', 65000, 'Pune'),
(2, 'Priya', 'Analytics', 55000, 'Mumbai'),
(3, 'Amit', 'Engineering', 75000, 'Bangalore'),
(4, 'Sneha', 'HR', 45000, 'Pune'),
(5, 'Karan', 'Analytics', 60000, 'Mumbai'),
(6, 'Neha', 'Engineering', 85000, 'Pune'),
(7, 'Rohan', 'HR', 50000, 'Delhi'),
(8, 'Anjali', 'Analytics', 70000, 'Bangalore');


select * from employees;


/* Level 1 — Beginner
No.	Problem
1	Display all employee records.
2	Display only employee names and salaries.
3	Find employees earning more than 60,000.
4	Find employees working in Pune.
5	Display unique departments.

Level 2 — Intermediate
No.	Problem
6	Find employees earning between 50,000 and 75,000.
7	Find employees in Engineering with salary above 70,000.
8	Find employees from Pune or Bangalore.
9	Display employees in descending salary order.
10	Find the three highest-paid employees.

Level 3 — Interview challenge
11. Find the second-highest salary using only the concepts learned today.
12. Find employees who are not from Pune.
13. Display unique combinations of department and city.
14. Find employees whose salary is greater than 60,000 and who are not from Mumbai.
15. Display employee names in alphabetical order and show only the first five records */


1. 
SELECT * FROM EMPLOYEES;

2. 
SELECT name, salary
from employees;

3.
SELECT name, salary
FROM employees
WHERE salary > 60000;

4. 
SELECT name, city  
from employees
where city = 'Pune';

5. 
SELECT DISTINCT department
from employees;

6.
SELECT name, salary 
from employees
where salary BETWEEN 50000 AND 75000;

7. 
SELECT name, salary, department
from employees
WHERE salary > 70000 AND department = 'Engineering';

8.  
SELECT name, city       
from employees
WHERE city IN ('Pune', 'Bangalore');

9. 
SELECT name, salary 
from employees
ORDER BY salary DESC;

10.
SELECT name, salary 
from employees
ORDER BY salary DESC
limit 3;


11.
SELECT name, salary 
from employees
ORDER BY salary DESC
limit 1 OFFSET 1;

12.
SELECT name, city 
from employees
where city <> 'Pune';

13. 
SELECT DISTINCT department, city       
from employees;
 
14. 
SELECT name, salary, city       
from employees
where salary > 60000 AND city <> 'Mumbai';

15. 
SELECT name 
from employees
ORDER BY name ASC
limit 5;
