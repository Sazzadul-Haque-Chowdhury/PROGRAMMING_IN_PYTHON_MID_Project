class Account:

    def __init__(
        self,
        account_number,
        name,
        age,
        phone,
        password,
        balance,
        status="Active"
    ):
        self.account_number = account_number
        self.name = name
        self.age = age
        self.phone = phone
        self.password = password
        self.balance = balance
        self.status = status

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        else:
            return False

    def change_password(self, new_password):
        self.password = new_password