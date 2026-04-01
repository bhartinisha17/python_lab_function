# -------------------------------
# Exercise 1: Area of Triangle
# -------------------------------
def calculate_area_triangle(base, height):
    return (base * height) / 2


# -------------------------------
# Exercise 2: Simple Interest
# -------------------------------
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


# -------------------------------
# Exercise 3: Apply Discount
# -------------------------------
def apply_discount(price, discount):
    return price - (price * discount / 100)


# -------------------------------
# Exercise 4: Convert Temperature
# -------------------------------
def convert_temperature(temp, unit):
    if unit.upper() == 'C':
        return (temp * 9/5) + 32
    elif unit.upper() == 'F':
        return (temp - 32) * 5/9
    else:
        return "Invalid unit"


# -------------------------------
# Exercise 5: Sum to N
# -------------------------------
def sum_to(n):
    return sum(range(1, n + 1))


# -------------------------------
# Exercise 6: Largest Number
# -------------------------------
def largest(a, b, c):
    return max(a, b, c)


# -------------------------------
# Exercise 7: Calculate Tip
# -------------------------------
def calculate_tip(bill, tip_percentage):
    return (bill * tip_percentage) / 100


# -------------------------------
# Exercise 8: Product (*args)
# -------------------------------
def product(*numbers):
    result = 1
    for num in numbers:
        result *= num
    return result


# -------------------------------
# Exercise 9: Basic Calculator
# -------------------------------
def basic_calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"
    else:
        return "Invalid operation"


# -------------------------------
# MAIN (All Function Calls)
# -------------------------------
def main():
    print("\n--- Running All Exercises ---\n")

    print('Exercise 1:', calculate_area_triangle(10, 5))
    print('Exercise 1:', calculate_area_triangle(7, 3))

    print('Exercise 2:', simple_interest(1000, 5, 2))
    print('Exercise 2:', simple_interest(1500, 3.5, 5))

    print('Exercise 3:', apply_discount(100, 25))
    print('Exercise 3:', apply_discount(80, 10))

    print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
    print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))

    print('Exercise 5:', sum_to(6))
    print('Exercise 5:', sum_to(10))

    print('Exercise 6:', largest(1, 2, 3))
    print('Exercise 6:', largest(10, 4, 2))

    print('Exercise 7:', calculate_tip(50, 20))

    print('Exercise 8:', product(2, 5, 5))
    print('Exercise 8:', product(-1, 4))

    print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
    print('Exercise 9 Result:', basic_calculator(10, 5, "add"))
    print('Exercise 9 Result:', basic_calculator(10, 5, "multiply"))
    print('Exercise 9 Result:', basic_calculator(10, 5, "divide"))


# Run program
main()