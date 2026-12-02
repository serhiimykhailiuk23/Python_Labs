
def fahrenheit_to_celsius():
    while True:
        try:
            fahrenheit = int(input("Enter temperature in Fahrenheit: "))
            break
        except ValueError:
            print("Error! Please enter a whole number.")

    celsius = (fahrenheit - 32) * 5 / 9

    print("Temperature in Celsius:", round(celsius, 1))


if __name__ == "__main__":
    fahrenheit_to_celsius()
