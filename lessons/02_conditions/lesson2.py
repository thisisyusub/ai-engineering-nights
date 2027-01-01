order_total = 24.5

if order_total >= 30:
    print('Free delivery')
else: 
    print('Delivery costs 3.00 AZN')

print('Order received')

# -------------------------------------

score = 12

if score >= 14:
    print('Passed')
elif score >= 10:
    print('Repeat the weak areas')
else:
    print('Repeat the phase')

# -------------------------------------

is_logged_in = True
messages_today = 45
is_premium = False

if not is_logged_in:
    print('Please log in')
elif is_premium or messages_today < 50:
    print('Message sent')
else:
    print('Daily limit reached')

# -------------------------------------

tip = None

if tip is None:
    print('Tip not found')
elif tip == 0:
    print('No tip')
else:
    print(f'Tip: {tip:.2f} AZN')