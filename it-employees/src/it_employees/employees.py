from abc import ABC, abstractmethod


class Employee(ABC):

    def __init__(self, employee_id, last_name):
        self.employee_id = employee_id
        self.last_name = last_name

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def calculate_taxes(self):
        pass

class HourlyEmployee(Employee):

    def __init__(self, employee_id, last_name, hourly_rate):
        super().__init__(employee_id, last_name)
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return 20.8 * 8 * self.hourly_rate

    def calculate_taxes(self):
        salary = self.calculate_salary()

        income_tax = salary * 0.18
        military_tax = salary * 0.015

        return income_tax + military_tax

class FixedSalaryEmployee(Employee):

    def __init__(self, employee_id, last_name, monthly_salary):
        super().__init__(employee_id, last_name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary

    def calculate_taxes(self):
        salary = self.calculate_salary()

        income_tax = salary * 0.18
        military_tax = salary * 0.015

        return income_tax + military_tax

class FOPEmployee(Employee):

    def __init__(self, employee_id, last_name, hourly_rate, tax_group=3):
        super().__init__(employee_id, last_name)
        self.hourly_rate = hourly_rate
        self.tax_group = tax_group

    def calculate_salary(self):
        hourly_salary = 20.8 * 8 * self.hourly_rate
        return hourly_salary * 1.10

    def calculate_taxes(self):
        salary = self.calculate_salary()

        single_tax = salary * 0.05
        social_contribution = 1760

        return single_tax + social_contribution

class SelfEmployedEmployee(Employee):

    def __init__(self, employee_id, last_name, price_per_line, lines_of_code):
        super().__init__(employee_id, last_name)
        self.price_per_line = price_per_line
        self.lines_of_code = lines_of_code

    def calculate_salary(self):
        return self.price_per_line * self.lines_of_code

    def calculate_taxes(self):
        salary = self.calculate_salary()

        income_tax = salary * 0.18
        military_tax = salary * 0.015
        social_contribution = 1760

        return income_tax + military_tax + social_contribution
