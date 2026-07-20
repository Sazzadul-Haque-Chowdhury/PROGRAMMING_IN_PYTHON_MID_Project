from excel_manager import ExcelManager
from account import Account
from utils import generate_account_number, validate_password, validate_phone


class Bank:

    def __init__(self):
        self.excel = ExcelManager()

    def start(self):
        self.excel.initialize_files()

        while True:

            print("\n" + "=" * 40)
            print("     CLI BANKING SYSTEM")
            print("=" * 40)
            print("1. Register")
            print("2. Login")
            print("3. Admin Login")
            print("4. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.register()

            elif choice == "2":
                self.login()

            elif choice == "3":
                self.admin_login()

            elif choice == "4":
                print("\nThank you for using our Banking System.")
                break

            else:
                print("\nInvalid choice. Please try again.")


    def register(self):
        print("\n=== Register New Account ===")

        name = input("Enter Full Name: ")

        while True:
            try:
                age = int(input("Enter Age: "))

                if age < 18:
                    print("You must be at least 18 years old to open an account.")
                else:
                    break
            except ValueError:
                print("Invalid input! Please enter numbers only.")

        while True:
            phone = input("Enter Phone Number: ")
            if not validate_phone(phone):
                continue

            existing_numbers = self.excel.get_all_phone_numbers()
            if phone in existing_numbers:
                print("This phone number is already registered.")
                continue
            break

        while True:
            password = input("Create Password: ")
            if not validate_password(password):
                continue
            confirm_password = input("Confirm Password: ")
            if password != confirm_password:
                print("Passwords do not match.")
                continue
            break
        
        while True:
            try:
                balance = float(input("Enter Initial Deposit: "))
                if balance < 0:
                    print("Deposit cannot be negative.")
                else:
                    break
            except ValueError:
                print("Please enter a valid amount.")

        account_number = generate_account_number()

        account = Account(
            account_number,
            name,
            age,
            phone,
            password,
            balance
        ) 
        self.excel.save_account(account)

        print("\n" + "=" * 40)
        print("    ACCOUNT CREATED SUCCESSFULLY")
        print("=" * 40)
        print("Account Number :", account.account_number)
        print("Name           :", account.name)
        print("Opening Balance:", account.balance)
        print("Status         :", account.status)
        print("\nPlease save your Account Number.")
        print("You will need it to log in.")


    def login(self):
        print("\n=== Account Login ===")

        account_number = int(input("Enter Account Number: "))
        password = input("Enter Password: ")
        account = self.excel.find_account(account_number)

        if account is None:
            print("Account not found.")
            return
        if account.password == password:
            print("\nLogin Successful!")
            print("Welcome", account.name)
            self.account_menu(account)
        else:
            print("Incorrect password.")   


    def admin_login(self):

        print("\n=== Admin Login ===")
        username = input("Enter Admin Username: ")
        password = input("Enter Admin Password: ")

        if username == "admin" and password == "admin123":
            print("\nAdmin Login Successful!")
            self.admin_menu()

        else:
            print("\nInvalid Admin Credentials.")


    def admin_menu(self):
        while True:
            print("\n" + "=" * 40)
            print("         ADMIN MENU")
            print("=" * 40)
            print("1. View All Accounts")
            print("2. Delete Account")
            print("3. Logout")
            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.view_all_accounts()

            elif choice == "2":
                self.delete_account()

            elif choice == "3":
                print("\nAdmin Logged Out.")
                break

            else:
                print("\nInvalid choice.")


    def view_all_accounts(self):

        accounts = self.excel.get_all_accounts()
        print("\n" + "=" * 50)
        print("           ALL ACCOUNTS")
        print("=" * 50)

        if not accounts:
            print("No accounts found.")
            return

        for account in accounts:
            account_info = {
                "Account Number": account[0],
                "Name": account[1],
                "Age": account[2],
                "Phone": account[3],
                "Balance": account[5],
                "Status": account[6]
            }
            for key, value in account_info.items():
                print(f"{key:<15}: {value}")

            print("-" * 50)


    def delete_account(self):
        print("\n=== Delete Account ===")

        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid Account Number.")
            return

        account = self.excel.get_account_details(account_number)

        if account is None:
            print("Account not found.")
            return

        print("\n" + "-" * 40)
        print("Account Found")
        print("-" * 40)
        print("Account Number :", account[0])
        print("Name           :", account[1])
        print("Age            :", account[2])
        print("Phone          :", account[3])
        print(f"Balance        : {account[5]:.2f}")
        print("Status         :", account[6])

        print("-" * 40)

        confirm = input("Delete this account? (yes/no): ").lower()

        if confirm != "yes":
            print("Deletion cancelled.")
            return

        self.excel.delete_account(account_number)
        self.excel.delete_transactions(account_number)

        print("\nAccount and transaction history deleted successfully.")


    def account_menu(self, account):
        while True:
            print("\n" + "=" * 40)
            print("        ACCOUNT MENU")
            print("=" * 40)

            print("1. View Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Transaction History")
            print("5. Update Account Information")
            print("6. Change Password")
            print("7. Logout")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                print("\nCurrent Balance:", account.balance)


            elif choice == "2":
                while True:
                    try:
                        amount = float(input("Enter deposit amount: "))
                        if amount <= 0:
                            print("Amount must be greater than zero.")
                        else:
                            account.deposit(amount)
                            self.excel.update_account(account)
                            self.excel.save_transaction(
                                account.account_number,
                                "Deposit",
                                amount,
                                account.balance
                            )
                            print("\nDeposit successful!")
                            print("New Balance:", account.balance)
                            self.print_receipt(
                                account,
                                "Deposit",
                                amount,
                                account.balance
                            )
                            break
                    except ValueError:
                        print("Please enter a valid amount.")


            elif choice == "3":
                while True:
                    try:
                        amount = float(input("Enter withdrawal amount: "))
                        if amount <= 0:
                            print("Amount must be greater than zero.")
                        else:
                            success = account.withdraw(amount)
                            if success:
                                self.excel.update_account(account)
                                self.excel.save_transaction(
                                    account.account_number,
                                    "Withdraw",
                                    amount,
                                    account.balance
                                )

                                print("\nWithdrawal successful!")
                                print("New Balance:", account.balance)
                                self.print_receipt(
                                    account,
                                    "Withdraw",
                                    amount,
                                    account.balance
                                )
                            else:
                                print("\nInsufficient balance.")
                            break
                    except ValueError:
                        print("Please enter a valid amount.")


            elif choice == "4":
                self.show_transaction_history(account)

            elif choice == "5":
                self.update_account_information(account)

            elif choice == "6":
                self.change_password(account)

            elif choice == "7":
                print("\nLogging out...")
                break

            else:
                print("\nInvalid choice.")
    

    def show_transaction_history(self, account):
        print("\n" + "=" * 40)
        print("     TRANSACTION HISTORY")
        print("=" * 40)
        transactions = self.excel.get_transactions(
            account.account_number
        )
        if not transactions:
            print("No transactions found.")
            return
        for transaction in transactions:
            print("\nTransaction ID:", transaction[0])
            print("Type:", transaction[2])
            print("Amount:", transaction[3])
            print("Balance:", transaction[4])
            print("Date:", transaction[5])
            print("Time:", transaction[6])
            print("-" * 40)

    
    def print_receipt(
        self,
        account,
        transaction_type,
        amount,
        balance
    ):
        print("\n" + "=" * 40)
        print("          BANK RECEIPT")
        print("=" * 40)
        print("Account Number :", account.account_number)
        print("Customer Name  :", account.name)
        print("Transaction    :", transaction_type)
        print("Amount         :", amount)
        print("Balance        :", balance)
        print("=" * 40)
        print("Thank you for banking with us!")
        print("=" * 40)


    def change_password(self, account):
        print("\n=== Change Password ===")

        current_password = input("Enter Current Password: ")
        if current_password != account.password:
            print("Incorrect current password.")
            return
        
        while True:
            new_password = input("Enter New Password: ")
            if not validate_password(new_password):
                continue

            confirm_password = input("Confirm New Password: ")

            if new_password != confirm_password:
                print("Passwords do not match.")
                continue
            break
        
        account.change_password(new_password)
        self.excel.update_account(account)
        print("Password changed successfully.")


    def update_account_information(self, account):

        print("\n=== Update Account Information ===")

        print(f"Current Name : {account.name}")
        print(f"Current Age  : {account.age}")
        print(f"Current Phone: {account.phone}")

        print("\nPress Enter to keep existing value.\n")
       
        new_name = input("New Name: ")
        if new_name.strip() != "":
            account.name = new_name

        while True:
            new_age = input("New Age: ")
            if new_age == "":
                break
            try:
                new_age = int(new_age)
                if new_age < 18:
                    print("Age must be at least 18.")
                elif new_age < account.age:
                    print("New age cannot be less than your current age.")
                else:
                    account.age = new_age
                    break
            except ValueError:
                print("Please enter numbers only.")

        while True:
            new_phone = input("New Phone Number: ")
            if new_phone == "":
                break
            if validate_phone(new_phone):
                account.phone = new_phone
                break

        self.excel.update_account(account)
        print("\nAccount information updated successfully.")