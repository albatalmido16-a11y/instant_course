from abc import ABC, abstractmethod


# ---------------------------------------------------------------
# Task 6: Abstract class
# ---------------------------------------------------------------
class Account(ABC):
    
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass


# ---------------------------------------------------------------
# Task 1-5: BankAccount class
# ---------------------------------------------------------------
class BankAccount(Account):
    # Task 4: class attributes
    bank_name = "National Bank of Egypt"
    total_accounts = 0

    def __init__(self, account_number, owner_name, balance):
        # Task 5: use the static method to validate the account number
        if not BankAccount.validate_account_number(account_number):
            raise ValueError(
                "Invalid account number: it must be exactly 10 digits."
            )
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance  # goes through the setter (validation)

        # Only reached if everything above was valid
        BankAccount.total_accounts += 1

    # Task 2: encapsulation with property / setter
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        # bool is a subclass of int, so it is rejected explicitly
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Balance must be a numeric value.")
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = value

    # Task 3: banking operations
    @staticmethod
    def _is_valid_amount(amount):
        return (
            not isinstance(amount, bool)
            and isinstance(amount, (int, float))
            and amount > 0
        )

    def deposit(self, amount):
        print(f"Depositing {amount} EGP...")
        if not BankAccount._is_valid_amount(amount):
            print("Deposit failed: Amount must be a number greater than zero.")
            return False
        self.__balance += amount
        print("Deposit successful.")
        return True

    def withdraw(self, amount):
        print(f"Withdrawing {amount} EGP...")
        if not BankAccount._is_valid_amount(amount):
            print("Withdrawal failed: Amount must be a number greater than zero.")
            return False
        if amount > self.__balance:
            print("Withdrawal failed: Insufficient balance.")
            return False
        self.__balance -= amount
        print("Withdrawal successful.")
        return True

    def display_info(self):
        print(f"Account Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: {self.balance} EGP")

    # Task 4: class methods
    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    # Task 5: static method
    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and len(account_number) == 10
            and account_number.isascii()
            and account_number.isdigit()
        )


# ---------------------------------------------------------------
# Task 7: Test cases
# ---------------------------------------------------------------
def main():
    # Valid accounts (different owners, numbers, and balances)
    account1 = BankAccount("1234567890", "Ahmed Ali", 5000)
    account2 = BankAccount("0987654321", "Sara Hassan", 12000)
    account3 = BankAccount("1122334455", "Omar Khaled", 300)

    # Example output from the assignment
    account1.display_info()
    account1.deposit(1000)
    print(f"Current Balance: {account1.balance} EGP")
    account1.withdraw(1500)
    print(f"Current Balance: {account1.balance} EGP")
    account1.withdraw(7000)
    print(f"Current Balance: {account1.balance} EGP")
    print(f"Total Accounts: {BankAccount.get_total_accounts()}")

    # Additional tests
    print("\n--- Other accounts ---")
    account2.display_info()
    account3.display_info()

    print("\n--- Negative initial balance ---")
    try:
        BankAccount("5555555555", "Test User", -100)
    except ValueError as error:
        print(f"Error: {error}")

    print("\n--- Invalid account number ---")
    try:
        BankAccount("12345", "Test User", 100)
    except ValueError as error:
        print(f"Error: {error}")

    print("\n--- Depositing a negative amount ---")
    account1.deposit(-50)
    print(f"Current Balance: {account1.balance} EGP")

    print("\n--- Accessing balance using the property ---")
    print(f"Balance of {account2.owner_name}: {account2.balance} EGP")

    print("\n--- Assigning balance using the setter ---")
    account3.balance = 800
    print(f"New valid balance: {account3.balance} EGP")
    try:
        account3.balance = -20
    except ValueError as error:
        print(f"Error: {error}")

    print("\n--- Changing the bank name ---")
    BankAccount.change_bank_name("Cairo Bank")
    print(f"Bank name: {account1.bank_name}")

    print("\n--- Abstract class ---")
    try:
        Account()
    except TypeError as error:
        print(f"Error: {error}")

    print("\n--- Total accounts ---")
    print(f"Total Accounts: {BankAccount.get_total_accounts()}")


if __name__ == "__main__":
    main()