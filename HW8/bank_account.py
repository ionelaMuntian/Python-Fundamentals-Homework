class BankAccount:
    def __init__(self, initial_balance=0):
        self._balance = 0
        self.balance = initial_balance  # use setter for validation

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient balance.")
        self._balance -= amount


# Test
account = BankAccount(100)
print("Initial Balance:", account.balance)

account.deposit(50)
print("After Deposit:", account.balance)

account.withdraw(30)
print("After Withdrawal:", account.balance)

try:
    account.withdraw(500)
except Exception as e:
    print("Error:", e)

try:
    account.deposit(-10)
except Exception as e:
    print("Error:", e)

try:
    account.balance = -100
except Exception as e:
    print("Error:", e)
