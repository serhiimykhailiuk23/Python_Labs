
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def get_decimal_input(prompt, allow_zero=False):
    while True:
        try:
            value = input(prompt).strip().replace(",", ".")

            number = Decimal(value)

            if not number.is_finite():
                print("Error! Please enter a valid numeric value.")
                continue

            if allow_zero:
                if number < 0:
                    print("Error! The value cannot be negative.")
                    continue
            else:
                if number <= 0:
                    print("Error! The value must be greater than zero.")
                    continue

            return number

        except InvalidOperation:
            print("Error! Please enter a numeric value.")


def get_deposit_term():
    while True:
        value = input("Enter the deposit term in years (default is 2): ").strip()

        if value == "":
            return 2

        try:
            years = int(value)

            if years <= 0:
                print("Error! The term must be greater than zero.")
                continue

            return years

        except ValueError:
            print("Error! Please enter a whole number of years.")


def deposit_calculator():
    cent = Decimal("0.01")

    deposit = get_decimal_input("Enter the initial deposit amount (UAH): ")
    annual_rate = get_decimal_input("Enter the annual interest rate (%): ", allow_zero=True)
    years = get_deposit_term()

    balance = deposit
    total_months = years * 12

    monthly_rate = annual_rate / Decimal("1200")

    print("\nMONTHLY DEPOSIT BREAKDOWN")
    print("-" * 65)
    print(f"{'Month':<12}{'Initial Amount':<19}{'Interest':<16}{'Balance':<15}")
    print("-" * 65)

    for month in range(1, total_months + 1):
        interest = (balance * monthly_rate).quantize(
            cent, rounding=ROUND_HALF_UP
        )

        old_balance = balance
        balance = (balance + interest).quantize(
            cent, rounding=ROUND_HALF_UP
        )

        print(
            f"{month:<12}"
            f"{old_balance:>14.2f} UAH "
            f"{interest:>10.2f} UAH "
            f"{balance:>10.2f} UAH"
        )

    print("-" * 65)
    print(f"Initial Amount: {deposit:.2f} UAH")
    print(f"Earned Interest: {(balance - deposit):.2f} UAH")
    print(f"Final Deposit Amount: {balance:.2f} UAH")


if __name__ == "__main__":
    deposit_calculator()
