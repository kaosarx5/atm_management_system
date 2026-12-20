
import sqlite3
import argparse
from pathlib import Path
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

BASE_DIR = Path(__file__).resolve().parent
DB_NAME = BASE_DIR / "atm_management.db"


# ---------------- DATABASE ----------------
def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    return conn


def init_database():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_number TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            pin TEXT NOT NULL,
            balance REAL NOT NULL DEFAULT 0
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_number TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # Default admin account
    cur.execute("SELECT id FROM admins WHERE username = ?", ("admin",))
    if cur.fetchone() is None:
        cur.execute(
            "INSERT INTO admins (username, password) VALUES (?, ?)",
            ("admin", "admin123")
        )

    # Demo customer account
    cur.execute(
        "SELECT id FROM customers WHERE account_number = ?",
        ("1001",)
    )
    if cur.fetchone() is None:
        cur.execute("""
            INSERT INTO customers
            (account_number, name, phone, email, pin, balance)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "1001",
            "John Doe",
            "01700000000",
            "john@example.com",
            "1234",
            50000.00
        ))

        cur.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            "1001", "DEPOSIT", 50000.00,
            "Opening balance",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

    conn.commit()
    conn.close()


# ---------------- HELPERS ----------------
def money(value):
    amount = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"৳{amount:,.2f}"


def get_amount(prompt):
    while True:
        try:
            raw_amount = Decimal(input(prompt).strip())
            amount = raw_amount.quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            if raw_amount.as_tuple().exponent < -2:
                print("Please enter an amount with at most 2 decimal places.")
                continue
            return float(amount)
        except InvalidOperation:
            print("Please enter a valid amount.")


def record_transaction(account_number, transaction_type, amount, description):
    with connect_db() as conn:
        conn.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            account_number,
            transaction_type,
            amount,
            description,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))


def pause():
    input("\nPress Enter to continue...")


# ---------------- ADMIN MODULE ----------------
def admin_login():
    print("\n========== ADMIN LOGIN ==========")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM admins WHERE username = ? AND password = ?",
        (username, password)
    )
    admin = cur.fetchone()
    conn.close()

    if admin:
        print("Login successful.")
        admin_menu()
    else:
        print("Invalid username or password.")
        pause()


def add_customer():
    print("\n---------- ADD CUSTOMER ----------")
    account = input("Account Number: ").strip()
    name = input("Customer Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    pin = input("4-digit PIN: ").strip()
    balance = get_amount("Opening Balance: ")

    if len(pin) != 4 or not pin.isdigit():
        print("PIN must contain exactly 4 digits.")
        return

    conn = connect_db()
    try:
        conn.execute("""
            INSERT INTO customers
            (account_number, name, phone, email, pin, balance)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (account, name, phone, email, pin, balance))
        conn.commit()

        record_transaction(
            account, "DEPOSIT", balance, "Opening balance"
        )
        print("Customer added successfully.")
    except sqlite3.IntegrityError:
        print("Account number already exists.")
    finally:
        conn.close()


def view_customers():
    print("\n---------- CUSTOMER LIST ----------")
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT account_number, name, phone, email, balance
        FROM customers
        ORDER BY id
    """)
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No customers found.")
        return

    print(f"{'Account':<12}{'Name':<20}{'Phone':<15}{'Balance':>15}")
    print("-" * 62)
    for account, name, phone, email, balance in rows:
        print(
            f"{account:<12}{name[:19]:<20}{(phone or ''):<15}{money(balance):>15}")


def view_customer_details():
    account = input("\nEnter Account Number: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT account_number, name, phone, email, balance
        FROM customers
        WHERE account_number = ?
    """, (account,))
    row = cur.fetchone()
    conn.close()

    if row is None:
        print("Customer not found.")
        return

    print("\n---------- CUSTOMER DETAILS ----------")
    print(f"Account Number : {row[0]}")
    print(f"Name           : {row[1]}")
    print(f"Phone          : {row[2]}")
    print(f"Email          : {row[3]}")
    print(f"Balance        : {money(row[4])}")


def update_customer():
    account = input("\nEnter Account Number: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM customers WHERE account_number = ?", (account,))
    if cur.fetchone() is None:
        conn.close()
        print("Customer not found.")
        return

    name = input("New Name: ").strip()
    phone = input("New Phone: ").strip()
    email = input("New Email: ").strip()

    cur.execute("""
        UPDATE customers
        SET name = ?, phone = ?, email = ?
        WHERE account_number = ?
    """, (name, phone, email, account))

    conn.commit()
    conn.close()
    print("Customer information updated successfully.")


def delete_customer():
    account = input("\nEnter Account Number: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT name FROM customers WHERE account_number = ?", (account,))
    row = cur.fetchone()

    if row is None:
        conn.close()
        print("Customer not found.")
        return

    confirm = input(f"Delete {row[0]} ({account})? (Y/N): ").strip().lower()
    if confirm == "y":
        cur.execute(
            "DELETE FROM transactions WHERE account_number = ?", (account,))
        cur.execute(
            "DELETE FROM customers WHERE account_number = ?", (account,))
        conn.commit()
        print("Customer deleted successfully.")
    else:
        print("Deletion cancelled.")

    conn.close()


def view_transaction_reports():
    print("\n---------- TRANSACTION REPORT ----------")
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT account_number, transaction_type, amount,
               description, created_at
        FROM transactions
        ORDER BY id DESC
    """)
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No transactions found.")
        return

    for row in rows:
        print(
            f"{row[4]} | Account: {row[0]} | "
            f"{row[1]:<9} | {money(row[2]):>12} | {row[3]}"
        )


def admin_menu():
    while True:
        print("\n======================================")
        print("        ATM MANAGEMENT SYSTEM")
        print("             ADMIN PANEL")
        print("======================================")
        print("1. Add Customer")
        print("2. Update Customer Information")
        print("3. Delete Customer")
        print("4. View Customer Details")
        print("5. View All Customers")
        print("6. View Transaction Reports")
        print("7. Logout")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_customer()
            pause()
        elif choice == "2":
            update_customer()
            pause()
        elif choice == "3":
            delete_customer()
            pause()
        elif choice == "4":
            view_customer_details()
            pause()
        elif choice == "5":
            view_customers()
            pause()
        elif choice == "6":
            view_transaction_reports()
            pause()
        elif choice == "7":
            print("Admin logged out.")
            break
        else:
            print("Invalid option.")


# ---------------- USER MODULE ----------------
def user_login():
    print("\n========== USER LOGIN ==========")
    account = input("Account Number: ").strip()
    pin = input("PIN: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT account_number, name, balance
        FROM customers
        WHERE account_number = ? AND pin = ?
    """, (account, pin))
    user = cur.fetchone()
    conn.close()

    if user:
        print(f"Welcome, {user[1]}!")
        user_menu(user[0])
    else:
        print("Invalid account number or PIN.")
        pause()


def get_user(account):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT account_number, name, phone, email, pin, balance
        FROM customers
        WHERE account_number = ?
    """, (account,))
    row = cur.fetchone()
    conn.close()
    return row


def balance_inquiry(account):
    user = get_user(account)
    print(f"\nAvailable Balance: {money(user[5])}")


def deposit(account):
    amount = get_amount("\nEnter deposit amount: ")

    with connect_db() as conn:
        conn.execute(
            "UPDATE customers SET balance = balance + ? WHERE account_number = ?",
            (amount, account)
        )
        conn.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            account, "DEPOSIT", amount, "Cash deposit",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))
    print(f"Deposit successful. Amount: {money(amount)}")


def withdraw(account):
    amount = get_amount("\nEnter withdrawal amount: ")

    with connect_db() as conn:
        cur = conn.execute(
            "SELECT balance FROM customers WHERE account_number = ?",
            (account,)
        )
        balance = cur.fetchone()[0]

        if amount > balance:
            print("Insufficient balance.")
            return

        conn.execute(
            "UPDATE customers SET balance = balance - ? WHERE account_number = ?",
            (amount, account)
        )
        conn.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            account, "WITHDRAW", amount, "Cash withdrawal",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))
    print(f"Withdrawal successful. Amount: {money(amount)}")


def transfer(account):
    receiver = input("\nReceiver Account Number: ").strip()

    if receiver == account:
        print("You cannot transfer money to your own account.")
        return

    amount = get_amount("Transfer Amount: ")

    with connect_db() as conn:
        receiver_row = conn.execute(
            "SELECT name FROM customers WHERE account_number = ?",
            (receiver,)
        ).fetchone()

        if receiver_row is None:
            print("Receiver account not found.")
            return

        sender_balance = conn.execute(
            "SELECT balance FROM customers WHERE account_number = ?",
            (account,)
        ).fetchone()[0]

        if amount > sender_balance:
            print("Insufficient balance.")
            return

        conn.execute(
            "UPDATE customers SET balance = balance - ? WHERE account_number = ?",
            (amount, account)
        )
        conn.execute(
            "UPDATE customers SET balance = balance + ? WHERE account_number = ?",
            (amount, receiver)
        )

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            account, "TRANSFER", amount,
            f"Transferred to {receiver}", now
        ))
        conn.execute("""
            INSERT INTO transactions
            (account_number, transaction_type, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            receiver, "RECEIVED", amount,
            f"Received from {account}", now
        ))

    print(
        f"Transfer successful. {money(amount)} sent to "
        f"{receiver_row[0]} ({receiver})."
    )


def mini_statement(account):
    print("\n---------- MINI STATEMENT ----------")
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT transaction_type, amount, description, created_at
        FROM transactions
        WHERE account_number = ?
        ORDER BY id DESC
        LIMIT 10
    """, (account,))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No transactions found.")
        return

    for row in rows:
        print(
            f"{row[3]} | {row[0]:<9} | "
            f"{money(row[1]):>12} | {row[2]}"
        )


def change_pin(account):
    old_pin = input("\nCurrent PIN: ").strip()

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT pin FROM customers WHERE account_number = ?",
        (account,)
    )
    current = cur.fetchone()[0]

    if old_pin != current:
        conn.close()
        print("Incorrect current PIN.")
        return

    new_pin = input("New 4-digit PIN: ").strip()
    confirm_pin = input("Confirm New PIN: ").strip()

    if len(new_pin) != 4 or not new_pin.isdigit():
        conn.close()
        print("PIN must contain exactly 4 digits.")
        return

    if new_pin != confirm_pin:
        conn.close()
        print("PIN confirmation does not match.")
        return

    cur.execute(
        "UPDATE customers SET pin = ? WHERE account_number = ?",
        (new_pin, account)
    )
    conn.commit()
    conn.close()

    print("PIN changed successfully.")


def user_menu(account):
    while True:
        user = get_user(account)

        print("\n======================================")
        print("             ATM SERVICES")
        print(f"          Welcome, {user[1]}")
        print("======================================")
        print("1. Balance Inquiry")
        print("2. Cash Withdrawal")
        print("3. Cash Deposit")
        print("4. Fund Transfer")
        print("5. Mini Statement")
        print("6. Change PIN")
        print("7. Logout")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            balance_inquiry(account)
            pause()
        elif choice == "2":
            withdraw(account)
            pause()
        elif choice == "3":
            deposit(account)
            pause()
        elif choice == "4":
            transfer(account)
            pause()
        elif choice == "5":
            mini_statement(account)
            pause()
        elif choice == "6":
            change_pin(account)
            pause()
        elif choice == "7":
            print("You have been logged out.")
            break
        else:
            print("Invalid option.")


# ---------------- MAIN PROGRAM ----------------
def main():
    global DB_NAME

    parser = argparse.ArgumentParser(
        description="ATM Management System - SQLite banking application"
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=DB_NAME,
        help="Path to the SQLite database (default: atm_management.db)"
    )
    args = parser.parse_args()

    DB_NAME = args.db.expanduser().resolve()
    DB_NAME.parent.mkdir(parents=True, exist_ok=True)

    init_database()

    while True:
        print("\n")
        print("==============================================")
        print("          ATM MANAGEMENT SYSTEM")
        print("==============================================")
        print("1. Admin Login")
        print("2. User Login")
        print("3. Exit")
        print("----------------------------------------------")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            admin_login()
        elif choice == "2":
            user_login()
        elif choice == "3":
            print("Thank you for using ATM Management System.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
