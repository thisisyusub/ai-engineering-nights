from dataclasses import dataclass

@dataclass
class Expense:
    category: str
    amount: float

class Tracker:
    def __init__(self, expenses: list[Expense] | None = None):
        if expenses is None:
            self.expenses: list[Expense] = []
        else:
            self.expenses = expenses

    def add(self, category: str, amount: float) -> Expense:
        if category.strip() == "":
            raise ValueError("category can't be empty")
        if  amount <= 0:
            raise ValueError("amount must be more than 0")
        new_expense = Expense(category.strip().lower(), amount)
        self.expenses.append(new_expense)
        return new_expense

    def total(self) -> float:
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return total

    def by_category(self) -> dict[str, float]:
        amount_by_category: dict[str, float] = {}
        for expense in self.expenses:
            current_amount = amount_by_category.get(expense.category, 0)
            amount_by_category[expense.category] = current_amount + expense.amount
        return amount_by_category