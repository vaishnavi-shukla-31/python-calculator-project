import math

print("===== ADVANCED PYTHON CALCULATOR =====")

while True:
    try:
        num1 = float(input("\nEnter first number: "))

        operator = input("Enter operator (+, -, *, /, %, //, **): ")

        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "sqrt":
           if num1 < 0:
                  print("Square root of a negative number is not possible.")
           else:
        print("Answer =", math.sqrt(num1))

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                print("❌ Division by zero is not allowed.")
                continue
            result = num1 / num2

        elif operator == "%":
            if num2 == 0:
                print("❌ Modulus by zero is not allowed.")
                continue
            result = num1 % num2

        elif operator == "//":
            if num2 == 0:
                print("❌ Floor division by zero is not allowed.")
                continue
            result = num1 // num2

        elif operator == "**":
            result = num1 ** num2

        else:
            print("❌ Invalid operator!")
            continue

        print(f"\n✅ Answer = {result}")

    except ValueError:
        print("❌ Invalid input! Please enter only numbers.")

    choice = input("\nDo you want to calculate again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for using the calculator! 😊")
        break
