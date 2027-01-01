import json

import pytest

from storage import load_expenses, save_expenses
from tracker import Expense

def test_save_and_load(tmp_path):
    path = str(tmp_path / "expenses.json")
    expenses = [Expense("çay", 2.5), Expense("taxi", 6)]
    save_expenses(path, expenses)
    assert load_expenses(path) == expenses

def test_missing_file(tmp_path):
    assert load_expenses(str(tmp_path / "nothing.json")) == []

def test_broken_file_is_not_hidden(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{oops", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        load_expenses(str(path))

def test_saving_twice_keeps_only_the_latest(tmp_path):
    path = str(tmp_path / "expenses.json")
    save_expenses(path, [Expense("taxi", 6)])
    save_expenses(path, [Expense("taxi", 6), Expense("coffee", 3)])
    assert load_expenses(path) == [Expense("taxi", 6), Expense("coffee", 3)]