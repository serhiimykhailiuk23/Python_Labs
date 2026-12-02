# IT Employees Management System

## Description

This project is a Python application for managing employees of an IT company.

The application supports four types of employees:
- Hourly employees.
- Fixed-salary employees.
- Individual entrepreneurs (FOP).
- Self-employed contractors working under civil-law contracts.

The program calculates monthly salaries and taxes, generates employees with random data, and sorts them by salary in descending order. If salaries are equal, employees are sorted alphabetically by last name.

## Features

- Object-oriented programming using an abstract base class.
- Automatic generation of employee data using Faker.
- Monthly salary and tax calculations.
- Sorting employees by salary and last name.
- Command-line interface (CLI) built with argparse.
- Filtering FOP employees by tax group, income, and taxes.
- Unit testing with unittest.

## Project Structure

```text
it-employees/
├── src/
│   └── it_employees/
│       ├── __init__.py
│       ├── employees.py
│       ├── generator.py
│       ├── report.py
│       └── cli.py
├── tests/
│   ├── test_employees.py
│   └── test_cli.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone or download the project.
2. Create a virtual environment:

```bash
py -m venv .venv
```

3. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

4. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

5. Set the source directory in PowerShell:

```powershell
$env:PYTHONPATH = "src"
```

## Usage

Display available commands:

```bash
py main.py --help
```

Filter FOP employees by tax group:

```bash
py main.py fop-group --group 3
```

Filter FOP employees by income:

```bash
py main.py fop-income --min 30000 --max 60000
```

Filter FOP employees by taxes:

```bash
py main.py fop-taxes --min 2000 --max 4000
```

## Testing

Run all unit tests:

```bash
py -m unittest discover -s tests -v
```

The tests cover salary calculations, tax calculations, employee sorting, and CLI commands.

## Technologies

- Python
- Faker
- argparse
- unittest
