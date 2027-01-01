import pytest

from tracker import Tracker, Expense

def test_add_cleans_the_category():
    tracker = Tracker()
    expense = tracker.add("  Coffee ", 4.5)
    assert expense.category == "coffee"
    assert tracker.total() == 4.5

def test_report_by_category():
    tracker = Tracker()
    tracker.add("  Coffee ", 3)
    tracker.add("  Coffee ", 4)
    tracker.add("  Taxi ", 5)
    by_category = tracker.by_category()
    assert by_category == {'coffee': 7, 'taxi': 5}

def test_blank_category_raises_error():
    tracker = Tracker()
    with pytest.raises(ValueError):
        tracker.add(category = " ", amount = 3)

def test_zero_amount_raises_error():
    tracker = Tracker()
    with pytest.raises(ValueError):
        tracker.add(category="Taxi", amount=0)
    assert tracker.total() == 0

def test_new_tracker_is_empty():
    tracker = Tracker()
    assert tracker.total() == 0
    assert tracker.by_category() == {}

def test_correct_total_with_one_expense():
    tracker = Tracker(expenses=[Expense(category="Taxi", amount=4.5)])
    assert tracker.total() == 4.5