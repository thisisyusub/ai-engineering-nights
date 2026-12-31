"""The 10 practice functions. Write your code under each description.

A function with no code yet returns None, so its test fails until you write it.
"""


# ---------------- PART 1: you have written these before ----------------


def total(prices: list[float]) -> float:
    """1. Return the sum of the prices. An empty list gives 0.

    total([1.5, 2.5])  ->  4.0
    """
    total = 0
    for price in prices:
        total += price

    return total

def clean_names(names: list[str]) -> list[str]:
    """2. Return the names trimmed and in lowercase, without the blank ones.

    clean_names(["  Milk ", "", "BREAD"])  ->  ["milk", "bread"]
    """
    return [name.strip().lower() for name in names if name.strip()]


def count_words(text: str) -> dict[str, int]:
    """3. Count each word. Capital and small letters are the same word.

    count_words("Tea and tea")  ->  {"tea": 2, "and": 1}
    """
    words_and_count:dict[str, int] = {}
    for word in text.split():
        formatted_word = word.strip().lower()
        current_count = words_and_count.get(formatted_word, 0)
        words_and_count[formatted_word] = current_count + 1

    return words_and_count

def most_common_word(text: str) -> str | None:
    """4. Return the word with the highest count, or None for empty text.

    most_common_word("tea milk tea")  ->  "tea"
    most_common_word("")              ->  None
    """
    counted_words = count_words(text)
    max_count = 0
    founded_word = None
    for word, count in counted_words.items():
        if count > max_count:
            max_count = count
            founded_word = word

    return founded_word

def last_messages(history: list[str], n: int = 5) -> list[str]:
    """9. Return the last n items. If n is 0, return an empty list.

    last_messages(["a", "b", "c"], 2)  ->  ["b", "c"]
    last_messages(["a", "b", "c"], 0)  ->  []
    """
    if n <= 0: return []
    return history[-n:]


# ---------------- PART 2: new, we will do these together ----------------


def group_by_shop(receipts: list[dict]) -> dict[str, list[dict]]:
    """5. Group the receipts by their "shop".

    Two receipts from Bravo and one from Araz give a dictionary with
    the key "Bravo" (a list of 2 receipts) and the key "Araz" (a list of 1).
    """
    groups: dict[str, list[dict]] = {}
    for receipt in receipts:
        shop:str = receipt['shop']
        if shop not in groups:
            groups[shop] = []
        groups[shop].append(receipt)

    return groups

def spend_by_shop(receipts: list[dict]) -> dict[str, float]:
    """6. Return the total spent in each shop.

    {"Bravo": 20.0, "Araz": 4.0}
    """
    total_by_group: dict[str, float] = {}
    group = group_by_shop(receipts)

    for shop, shop_receipts in group.items():
        total = 0
        for receipt in shop_receipts:
            total += receipt['total']
        total_by_group[shop] = total
    return total_by_group

def truncate(text: str, limit: int = 20, suffix: str = "...") -> str:
    """7. Shorten text that is longer than limit. The suffix counts too.

    truncate("hello", limit=10)       ->  "hello"
    truncate("hello world", limit=8)  ->  "hello..."
    """

    current_word_length = len(text)
    max_limit = limit - len(suffix)

    if(current_word_length <= limit): return text
    return  f'{text[:max_limit]}{suffix}'

def chunk(items: list, size: int) -> list[list]:
    """8. Split a list into groups of size. Raise ValueError if size is below 1.

    chunk([1, 2, 3, 4, 5], 2)  ->  [[1, 2], [3, 4], [5]]
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    groups = []
    for start in range(0, len(items), size):
        groups.append(items[start: start+size])
    return groups


def format_message(role: str, content: str, *, shout: bool = False) -> str:
    """10. Return "role: content". With shout=True, the content is in capitals.

    format_message("user", "Hi")              ->  "user: Hi"
    format_message("user", "Hi", shout=True)  ->  "user: HI"
    """
    last_content = content
    if shout: 
       last_content = content.upper()
    return f"{role}: {last_content}"

