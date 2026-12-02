
import argparse

from it_employees.generator import generate_employees
from it_employees.employees import FOPEmployee
from it_employees.report import sort_employees, display_employees


def main():
    parser = argparse.ArgumentParser(
        description="IT company employee management"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    group_parser = subparsers.add_parser(
        "fop-group",
        help="Filter FOP employees by tax group"
    )
    group_parser.add_argument(
        "--group",
        type=int,
        choices=[1, 2, 3],
        required=True
    )

    income_parser = subparsers.add_parser(
        "fop-income",
        help="Filter FOP employees by income"
    )
    income_parser.add_argument("--min", type=float, default=0)
    income_parser.add_argument("--max", type=float, default=float("inf"))

    taxes_parser = subparsers.add_parser(
        "fop-taxes",
        help="Filter FOP employees by paid taxes"
    )
    taxes_parser.add_argument("--min", type=float, default=0)
    taxes_parser.add_argument("--max", type=float, default=float("inf"))

    args = parser.parse_args()

    employees = generate_employees(100)

    fop_employees = [
        employee for employee in employees
        if isinstance(employee, FOPEmployee)
    ]

    if args.command == "fop-group":
        filtered = [
            employee for employee in fop_employees
            if employee.tax_group == args.group
        ]

    elif args.command == "fop-income":
        filtered = [
            employee for employee in fop_employees
            if args.min <= employee.calculate_salary() <= args.max
        ]

    else:
        filtered = [
            employee for employee in fop_employees
            if args.min <= employee.calculate_taxes() <= args.max
        ]

    filtered = sort_employees(filtered)

    if filtered:
        display_employees(filtered)
    else:
        print("No employees found matching the specified criteria.")


if __name__ == "__main__":
    main()
