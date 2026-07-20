from openpyxl import Workbook, load_workbook
from account import Account
from utils import generate_transaction_id
from datetime import datetime
import os



class ExcelManager:
    def __init__(self):
        self.accounts_file = "accounts.xlsx"
        self.transactions_file = "transactions.xlsx"

    def create_accounts_file(self):
        if not os.path.exists(self.accounts_file):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Accounts"
            headers = [
                "Account Number",
                "Name",
                "Age",
                "Phone",
                "Password",
                "Balance",
                "Status"
            ]
            sheet.append(headers)
            workbook.save(self.accounts_file)
            print("accounts.xlsx created successfully.")
        else:
            print("accounts.xlsx already exists.")

    def create_transactions_file(self):
        if not os.path.exists(self.transactions_file):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Transactions"
            headers = [
                "Transaction ID",
                "Account Number",
                "Transaction Type",
                "Amount",
                "Balance",
                "Date",
                "Time"
            ]
            sheet.append(headers)
            workbook.save(self.transactions_file)
            print("transactions.xlsx created successfully.")
        else:
            print("transactions.xlsx already exists.")


    def initialize_files(self):
        self.create_accounts_file()
        self.create_transactions_file()


    def save_account(self, account):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        sheet.append([
            account.account_number,
            account.name,
            account.age,
            account.phone,
            account.password,
            account.balance,
            account.status
        ])
        workbook.save(self.accounts_file)
        print("Account saved successfully.")
    print("")


    def find_account(self, account_number):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[0] == account_number:
                return Account(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5],
                    row[6]
                )
        return None
    

    def update_account(self, account):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        for row in sheet.iter_rows(min_row=2):
            if row[0].value == account.account_number:
                row[1].value = account.name
                row[2].value = account.age
                row[3].value = account.phone
                row[4].value = account.password
                row[5].value = account.balance
                row[6].value = account.status
                break
        workbook.save(self.accounts_file)
        print("Account updated successfully.")


    def save_transaction(self, account_number, transaction_type, amount, balance):
        workbook = load_workbook(self.transactions_file)
        sheet = workbook.active
        transaction_id = generate_transaction_id()
        current_time = datetime.now()
        sheet.append([
            transaction_id,
            account_number,
            transaction_type,
            amount,
            balance,
            current_time.strftime("%Y-%m-%d"),
            current_time.strftime("%H:%M:%S")
        ])
        workbook.save(self.transactions_file)
        print("Transaction saved successfully.")
    

    def get_transactions(self, account_number):
        workbook = load_workbook(self.transactions_file)
        sheet = workbook.active
        transactions = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[1] == account_number:
                transactions.append(row)
        return transactions
    

    def get_all_accounts(self):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        accounts = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            accounts.append(row)
        return accounts
    
    def get_account_details(self, account_number):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[0] == account_number:
                return row
        return None
    
    def delete_account(self, account_number):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        for row in range(2, sheet.max_row + 1):
            if sheet.cell(row=row, column=1).value == account_number:
                sheet.delete_rows(row)
                workbook.save(self.accounts_file)
                return True
        return False
    
    def delete_transactions(self, account_number):
        workbook = load_workbook(self.transactions_file)
        sheet = workbook.active
        rows_to_delete = []
        for row in range(2, sheet.max_row + 1):
            if sheet.cell(row=row, column=2).value == account_number:
                rows_to_delete.append(row)
        for row in reversed(rows_to_delete):
            sheet.delete_rows(row)
        workbook.save(self.transactions_file)

    def get_all_phone_numbers(self):
        workbook = load_workbook(self.accounts_file)
        sheet = workbook.active
        phone_numbers = set()
        for row in sheet.iter_rows(min_row=2, values_only=True):
            phone_numbers.add(str(row[3]))
        return phone_numbers