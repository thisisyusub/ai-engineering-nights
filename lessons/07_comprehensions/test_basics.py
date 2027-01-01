import pytest

import basics as b

RECEIPTS = [
    {"shop": "Bravo", "total": 12.5},
    {"shop": "Araz", "total": 4.0},
    {"shop": "Bravo", "total": 7.5},
]


def test_1_total():
    assert b.total([1.5, 2.5]) == 4.0
    assert b.total([]) == 0


def test_2_clean_names():
    assert b.clean_names(["  Milk ", "", "BREAD", "   "]) == ["milk", "bread"]


def test_3_count_words():
    assert b.count_words("Tea and tea and milk") == {"tea": 2, "and": 2, "milk": 1}


def test_4_most_common_word():
    assert b.most_common_word("tea milk tea") == "tea"
    assert b.most_common_word("") is None


def test_5_group_by_shop():
    groups = b.group_by_shop(RECEIPTS)
    assert list(groups) == ["Bravo", "Araz"]
    assert len(groups["Bravo"]) == 2


def test_6_spend_by_shop():
    assert b.spend_by_shop(RECEIPTS) == {"Bravo": 20.0, "Araz": 4.0}


def test_7_truncate():
    assert b.truncate("hello", limit=10) == "hello"
    assert b.truncate("hello world", limit=8) == "hello..."
    assert b.truncate("hello world", limit=6, suffix="~") == "hello~"


def test_8_chunk():
    assert b.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert b.chunk([], 2) == []
    with pytest.raises(ValueError):
        b.chunk([1], 0)


def test_9_last_messages():
    history = ["a", "b", "c"]
    assert b.last_messages(history, 2) == ["b", "c"]
    assert b.last_messages(history, 10) == ["a", "b", "c"]
    assert b.last_messages(history, 0) == []
    assert history == ["a", "b", "c"]


def test_10_format_message():
    assert b.format_message("user", "Hi") == "user: Hi"
    assert b.format_message("user", "Hi", shout=True) == "user: HI"
    with pytest.raises(TypeError):
        b.format_message("user", "Hi", True)

def test_11_most_common_is_not_first():
    assert b.most_common_word("milk tea tea") == "tea"

def test_12_no_receipts():
    assert b.group_by_shop([]) == {}
    assert b.spend_by_shop([]) == {}

def test_13_chunk_other_sizes():
    assert b.chunk([1, 2, 3, 4, 5, 6], 3) == [[1, 2, 3], [4, 5, 6]]
    assert b.chunk([1, 2, 3], 1) == [[1], [2], [3]]