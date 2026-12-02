import unittest
from it_employees.report import sort_employees

from it_employees.employees import (
    HourlyEmployee,
    FixedSalaryEmployee,
    FOPEmployee,
    SelfEmployedEmployee
)


class TestHourlyEmployee(unittest.TestCase):

    def test_calculate_salary(self):
        employee = HourlyEmployee(1234567890, "Ivanenko", 200)

        expected_salary = 20.8 * 8 * 200

        self.assertEqual(
            employee.calculate_salary(),
            expected_salary
        )

    def test_calculate_taxes(self):
        employee = HourlyEmployee(1234567890, "Ivanenko", 200)

        expected_taxes = employee.calculate_salary() * 0.195

        self.assertAlmostEqual(
            employee.calculate_taxes(),
            expected_taxes
        )
class TestFixedSalaryEmployee(unittest.TestCase):

    def test_calculate_salary(self):
        employee = FixedSalaryEmployee(1234567891, "Petrenko", 40000)

        self.assertEqual(
            employee.calculate_salary(),
            40000
        )

    def test_calculate_taxes(self):
        employee = FixedSalaryEmployee(1234567891, "Petrenko", 40000)

        expected_taxes = 40000 * 0.195

        self.assertAlmostEqual(
            employee.calculate_taxes(),
            expected_taxes
        )
class TestFOPEmployee(unittest.TestCase):

    def test_calculate_salary(self):
        employee = FOPEmployee(1234567892, "Shevchenko", 200)

        expected_salary = 20.8 * 8 * 200 * 1.10

        self.assertAlmostEqual(
            employee.calculate_salary(),
            expected_salary
        )

    def test_calculate_taxes(self):
        employee = FOPEmployee(1234567892, "Shevchenko", 200)

        expected_salary = employee.calculate_salary()
        expected_taxes = expected_salary * 0.05 + 1760

        self.assertAlmostEqual(
            employee.calculate_taxes(),
            expected_taxes
        )
class TestSelfEmployedEmployee(unittest.TestCase):

    def test_calculate_salary(self):
        employee = SelfEmployedEmployee(
            1234567893, "Kovalenko", 5, 1000
        )

        expected_salary = 5 * 1000

        self.assertEqual(
            employee.calculate_salary(),
            expected_salary
        )

    def test_calculate_taxes(self):
        employee = SelfEmployedEmployee(
            1234567893, "Kovalenko", 5, 1000
        )

        expected_taxes = 5000 * 0.195 + 1760

        self.assertAlmostEqual(
            employee.calculate_taxes(),
            expected_taxes
        )
class TestEmployeeSorting(unittest.TestCase):

    def test_sort_by_salary_and_last_name(self):
        employees = [
            FixedSalaryEmployee(1, "Shevchenko", 30000),
            FixedSalaryEmployee(2, "Ivanenko", 50000),
            FixedSalaryEmployee(3, "Kovalenko", 30000),
        ]

        sorted_employees = sort_employees(employees)

        expected_order = [
            "Ivanenko",
            "Kovalenko",
            "Shevchenko"
        ]

        actual_order = [
            employee.last_name for employee in sorted_employees
        ]

        self.assertEqual(actual_order, expected_order)

if __name__ == "__main__":
    unittest.main()