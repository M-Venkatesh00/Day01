# Employee Payroll Calculator

## Project Overview

A menu-driven Employee Payroll Calculator developed using Python.

## Features

- Add Employee
- Update Employee Salary
- Delete Employee
- Search Employee
- Display Employees
- Calculate Gross Salary
- Calculate Tax
- Calculate Net Salary
- JSON Storage
- Input Validation
- Exception Handling

## Folder Structure

```
employee_payroll/
│
├── app.py
├── payroll.py
├── employee.py
├── validator.py
├── storage.py
├── helper.py
├── employees.json
├── README.md
└── requirements.txt
```

## Salary Formula

Gross Salary

```
Basic Salary + HRA + DA + Bonus
```

Tax

```
Gross Salary × Tax Percentage
```

Net Salary

```
Gross Salary − Tax
```

## Requirements

Python 3.11+

## Run

```
cd employee_payroll
python app.py
```