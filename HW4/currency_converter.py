data = [
    (100, 'USD', 'EUR', 0.83),
    (100, 'USD', 'CAD', 1.27),
    (100, 'CAD', 'EUR', 0.65)
]

for amount, from_curr, to_curr, rate in data:
    converted = amount * rate
    print(f"{amount} {from_curr} = {converted:.2f} {to_curr}")
