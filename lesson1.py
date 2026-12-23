## VARIABLES
first_name = "Kanan"
years_coding = 7

print(first_name)
print(years_coding)

years_coding = years_coding + 1
print(years_coding)

## NUMBERS
coffees = 3
price = 4.5
people = 2

total = coffees * price
per_person =   total / people
print(total)
print(per_person)
print(round(per_person, 1))
print(10/5)

## TEXT
shop = "  bravo market "

clean_shop = shop.strip()

print(clean_shop)
print(clean_shop.upper())        
print(len(clean_shop))

## F-strings
print(f'{first_name} has {years_coding} years of experience')
print(f'{coffees} coffees cost {total:.2f} AZN')
print(f'Each person pays {per_person} AZN')