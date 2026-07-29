CREATE DATABASE companydb;
USE companydb;

CREATE TABLE departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100)
);

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    department_id INT,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

INSERT INTO departments (department_name)
VALUES
('HR'),
('IT'),
('Finance');

SELECT * FROM departments;

INSERT INTO employees(name, age, department_id)
VALUES
('Parth',21,2),
('Rahul',24,1),
('Amit',22,3);

SELECT * FROM employees;

SELECT
employees.name,
employees.age,
departments.department_name
FROM employees
JOIN departments
ON employees.department_id = departments.id;
