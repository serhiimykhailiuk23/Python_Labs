
def sort_employees(employees):
    return sorted(
        employees,
        key=lambda employee: (
            -employee.calculate_salary(),
            employee.last_name.lower()
        )
    )


def display_employees(employees):
    print(
        f"{'ID':<12}"
        f"{'Last Name':<20}"
        f"{'Salary':>15}"
        f"{'Total Taxes':>15}"
    )

    print("-" * 62)

    for employee in employees:
        print(
            f"{employee.employee_id:<12}"
            f"{employee.last_name:<20}"
            f"{employee.calculate_salary():>15.2f}"
            f"{employee.calculate_taxes():>15.2f}"
        )
