import json
from storage import load_lines

def parse_line(line:str) -> tuple[str, float] | None:
    try:
        shop, amount = line.split(";")
        return (shop, float(amount))
    except ValueError:
        return None
#--------------------------------------------------

totals: dict[str, float] = {}
skipped = 0

for line in load_lines("receipts.txt"):
    receipt = parse_line(line)
    if(receipt is None):
        skipped+=1
    else:
        shop, amount = receipt
        current_amount = totals.get(shop, 0)
        totals[shop] = current_amount + amount

for shop, total in totals.items():
    print(f'{shop}: {total:.2f} AZN')

print(f'Skipped: {skipped}')
#--------------------------------------------------
if totals:
    with open('totals.json', 'w', encoding='utf-8') as file:
        json.dump(totals, file, ensure_ascii=False, indent=2)