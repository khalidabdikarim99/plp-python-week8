
# Personal Mini-Toolkit
# A menu-driven program with three useful tools.

# List for storing tasks
tasks = []

# List for storing numbers
numbers = []


# TOOL 1: TASK MANAGER
def task_manager():
    while True:
        print("\n--- TASK MANAGER ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")

            if task.strip():
                tasks.append(task)
                print("Task added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

                try:
                    task_number = int(input("Enter task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


# TOOL 2: BASIC CALCULATOR
def calculator():
    print("\n--- BASIC CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("\nSelect an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        operation = input("Choose an operation: ")

        if operation == "1":
            result = num1 + num2
            print(f"Result: {result}")

        elif operation == "2":
            result = num1 - num2
            print(f"Result: {result}")

        elif operation == "3":
            result = num1 * num2
            print(f"Result: {result}")

        elif operation == "4":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"Result: {result}")

        else:
            print("Invalid operation.")

    except ValueError:
        print("Invalid input. Please enter numbers only.")


# TOOL 3: EVEN AND ODD CHECKER
def number_checker():
    numbers.clear()

    print("\n--- EVEN AND ODD CHECKER ---")
    print("Enter numbers one at a time.")
    print("Type 'done' when you have finished.")

    while True:
        value = input("Enter a number: ")

        if value.lower() == "done":
            break

        try:
            number = int(value)
            numbers.append(number)

        except ValueError:
            print("Please enter a whole number or type 'done'.")

    if len(numbers) == 0:
        print("No numbers were entered.")
        return

    even_count = 0
    odd_count = 0

    print("\nNumber Results:")

    for number in numbers:
        if number % 2 == 0:
            print(f"{number} is Even")
            even_count += 1
        else:
            print(f"{number} is Odd")
            odd_count += 1

    print("\nSummary:")
    print(f"Total numbers: {len(numbers)}")
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")


# MAIN PROGRAM
def main():
    while True:
        print("\n================================")
        print("       PERSONAL MINI-TOOLKIT")
        print("================================")
        print("1. Task Manager")
        print("2. Basic Calculator")
        print("3. Even and Odd Checker")
        print("4. Exit")
        print("================================")

        choice = input("Select a tool (1-4): ")

        if choice == "1":
            task_manager()

        elif choice == "2":
            calculator()

        elif choice == "3":
            number_checker()

        elif choice == "4":
            print("\nThank you for using Personal Mini-Toolkit!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


# Start the program
if __name__ == "__main__":
    main()
