import json
from dataclasses import asdict
from tracker import Expense

def save_expenses(path: str, expenses: list[Expense]) -> None:
    data = [asdict(expense) for expense in expenses]
    with open(path, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=2)

def load_expenses(path: str) -> list[Expense]:
    try:
        with open(path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return [Expense(item["category"], item["amount"]) for item in data]
    except FileNotFoundError:
        return []
    
