name = "Alice"
age = 30
balance = 1234.56789
membership_date = "2023-08-12"
status = True

# 1. Introduction
print(f"Hello, my name is {name} and I am {age} years old.")

# 2. Balance formatting
print(f"Account Balance: ${balance:>10.2f}")  # width=10, right aligned, 2 decimals

# 3. Membership date
print(f"Member since: {membership_date}")

# 4. Boolean status sentence
print(f"Active member: {'Yes' if status else 'No'}")
