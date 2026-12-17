class Wallet:
    def __init__(self, amount):
        self.amount = amount

    def __eq__(self, other):
        return self.amount == other.amount


x = Wallet(50)
y = Wallet(50)

print(x == y)
print(x is y)


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def statement(self):
        return self.owner + ": " + str(self.balance)


acc = BankAccount("Asha")
acc.deposit(200)
acc.withdraw(50)
acc.withdraw(500)

print(acc.statement())