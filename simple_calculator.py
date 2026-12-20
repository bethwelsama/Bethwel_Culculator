
history = []

while True:
    print("\n===== WELCOME TO OUR CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. View calculation history")
    print("6. Exit")

    choice = input("Choose an operation (1-6): ")

    if choice == "6":
        print("Calculator closed. Goodbye!")
        break

    if choice == "5":
        print("\n===== CALCULATION HISTORY =====")

        if len(history) == 0:
            print("No calculations yet.")
        else:
            for item in history:
                print(item)

        continue

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please try again.")
        continue

    valid_input = True

    try:
        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))

    except ValueError:
        print("Please enter numbers only!")
        valid_input = False

    finally:
        print("Number input attempt finished.")

    if not valid_input:
        continue

    if choice == "1":
        result = number1 + number2
        operation = "+"

    elif choice == "2":
        result = number1 - number2
        operation = "-"

    elif choice == "3":
        result = number1 * number2
        operation = "*"

    elif choice == "4":
        if number2 == 0:
            print("Cannot divide by zero!")
            continue
        else:
            result = number1 / number2
            operation = "/"

    print("Answer is:", result)

    history.append(
        f"{number1} {operation} {number2} = {result}"
    )

    print("Thank you for using our calculator!")












