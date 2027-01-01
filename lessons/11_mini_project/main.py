import sys

from storage import load_expenses, save_expenses
from tracker import Tracker

PATH = "expenses.json"
USAGE = """Usage:
  main.py add <category> <amount>
  main.py report"""

def run(args: list[str]) -> None:
    if not args:
        print(USAGE)
        return

    tracker = Tracker(load_expenses(PATH))
    command = args[0]

    if command == "add":
        if len(args) != 3:
            print(USAGE)
            return
        
        category = args[1]

        try:
            amount = float(args[2])
        except ValueError:
            print("Error: amount must be a number")
            return

        try:
            expense = tracker.add(category, amount)
            save_expenses(PATH, tracker.expenses)
            print(f'Added: {expense.category} {expense.amount:.2f} AZN')
        except ValueError as error:
            print(f'Error: {error}')
            return
    elif command == "report":
        for category, amount in tracker.by_category().items():
            print(f'{category}: {amount:.2f} AZN')
        print(f'Total: {tracker.total():.2f} AZN')
    else:
        print(f'Unknown command: {command}')
        print(USAGE)

if __name__ == "__main__":
    run(sys.argv[1:])