import random
from faker import Faker

from it_employees.employees import (
    HourlyEmployee,
    FixedSalaryEmployee,
    FOPEmployee,
    SelfEmployedEmployee
)


fake = Faker("uk_UA")


def generate_employees(count=20):
    employees = []
    used_ids = set()

    for _ in range(count):
        employee_id = random.randint(1000000000, 9999999999)

        while employee_id in used_ids:
            employee_id = random.randint(1000000000, 9999999999)

        used_ids.add(employee_id)

        last_name = fake.last_name()
        employee_type = random.randint(1, 4)

        if employee_type == 1:
            employee = HourlyEmployee(
                employee_id,
                last_name,
                random.randint(150, 800)
            )

        elif employee_type == 2:
            employee = FixedSalaryEmployee(
                employee_id,
                last_name,
                random.randint(25000, 100000)
            )

        elif employee_type == 3:
            employee = FOPEmployee(
                employee_id,
                last_name,
                random.randint(150, 800),
                random.randint(1, 3)
            )

        else:
            employee = SelfEmployedEmployee(
                employee_id,
                last_name,
                random.randint(1, 10),
                random.randint(500, 10000)
            )

        employees.append(employee)

    return employees