FILE_NAME = "expenses.txt"


def load_expenses():
    expenses = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    expenses.append(float(line))
    except FileNotFoundError:
        pass
    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for expense in expenses:
            file.write(f"{expense}\n")


def main():
    print("Welcome to the Daily Expense Tracker!")
    print("\nMenu:")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. Calculate total and average expense")
    print("4. Clear all expenses")
    print("5. Exit")


    gastos_totales = load_expenses()


    while True:
        try:
            pedido = int(input("\\nEnter your choice (1-5): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue
    
    
        if pedido == 1:
            try:
                gasto = float(input("Enter expense amount: "))
                if gasto < 0:
                    print("Expense amount cannot be negative.")
                    continue
                gastos_totales.append(gasto)
                save_expenses(gastos_totales)
                print("Expense added successfully!")
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
    
    
        elif pedido == 2:
            if len(gastos_totales) == 0:
                print("No expenses recorded yet.")
            else:
                print("your expenses:")
                for i in range(len(gastos_totales)):
                    print(f"{i + 1}. {gastos_totales[i]:.2f}")
    
    
        elif pedido == 3:
            if len(gastos_totales) == 0:
                print("No expenses recorded yet.")
            else:
                total = sum(gastos_totales)
                promedio = total / len(gastos_totales)
                print(f"Total expense: {total:.2f}")
                print(f"Average expense: {promedio:.2f}")
    
    
        elif pedido == 4:
            confirm = input("Are you sure you want to clear all expenses? (y/n): ").lower()
            if confirm == "y":
                gastos_totales.clear()
                save_expenses(gastos_totales)
                print("All expenses cleared.")
            else:
                print("Operation cancelled.")
    
    
        elif pedido == 5:
            print("Exiting the Daily Expense Tracker. Goodbye!")
            break
    
    
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
