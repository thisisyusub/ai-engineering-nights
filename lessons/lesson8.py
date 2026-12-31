from storage import save_history, load_history, load_lines

raw_prices = ["12.5", "abc", "3", "", "7.25"]

def parse_price(text: str) -> float | None:
    try:
        number = float(text)
        return number
    except ValueError:
        return None

total_price = 0
unreadable_price_count = 0
for raw_price in raw_prices:
    parsed_price = parse_price(raw_price)

    if(parsed_price is None):
        unreadable_price_count+=1
    else:
        total_price += parsed_price

print(f'Total: {total_price}')
print(f'Unreadable: {unreadable_price_count}')
#-------------------------------------------------------------

def save_lines(path: str, lines: list[str]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(f'{line}\n')

save_lines("chat.txt", ["Salam", "RAG nədir?", "Sağ ol"])

for number, line in enumerate(load_lines("chat.txt"), start=1):
    print(f"{number}. {line}")

print(load_lines("missing.txt"))
#-------------------------------------------------------------
history = [
    {"role": "user", "content": "RAG nədir?"},
    {"role": "assistant", "content": "Sənədlərdən cavab tapmaq üsuludur."},
]   

save_history("history.json", history)
for message in load_history("history.json"):
    print(f"{message['role']}: {message['content']}")

save_lines("broken.json", ["{oops"])
print(load_history("broken.json"))
print(load_history("missing.json"))