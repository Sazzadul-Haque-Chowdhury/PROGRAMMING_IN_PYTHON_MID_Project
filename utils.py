from openpyxl import load_workbook
import os

def generate_account_number():
    file_name = "accounts.xlsx"
    if not os.path.exists(file_name):
        return 1001
    workbook = load_workbook(file_name)
    sheet = workbook.active
    last_row = sheet.max_row
    if last_row == 1:
        return 1001
    last_account = sheet.cell(row=last_row, column=1).value
    return last_account + 1


def generate_transaction_id():
    file_name = "transactions.xlsx"
    if not os.path.exists(file_name):
        return 1
    workbook = load_workbook(file_name)
    sheet = workbook.active
    last_row = sheet.max_row
    if last_row == 1:
        return 1
    last_id = sheet.cell(row=last_row, column=1).value
    return last_id + 1


def validate_password(password):
    if not password.isdigit():
        print("Password must contain numbers only.")
        return False
    if len(password) < 4:
        print("Password must be at least 4 digits long.")
        return False
    return True


def validate_phone(phone):
    if not phone.isdigit():
        print("Phone number must contain digits only.")
        return False
    if len(phone) != 11:
        print("Phone number must be exactly 11 digits.")
        return False
    return True