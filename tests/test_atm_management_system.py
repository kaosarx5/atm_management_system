import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import atm_management_system as atm


class ATMManagementTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_db = atm.DB_NAME
        atm.DB_NAME = Path(self.temp_dir.name) / "test.db"
        atm.init_database()

    def tearDown(self):
        atm.DB_NAME = self.original_db
        self.temp_dir.cleanup()

    def get_balance(self, account="1001"):
        with atm.connect_db() as conn:
            row = conn.execute(
                "SELECT balance FROM customers WHERE account_number = ?",
                (account,),
            ).fetchone()
        return row[0]

    def test_demo_admin_and_customer_are_created(self):
        with atm.connect_db() as conn:
            admin = conn.execute(
                "SELECT username FROM admins WHERE username = 'admin'"
            ).fetchone()
            customer = conn.execute(
                "SELECT account_number FROM customers WHERE account_number = '1001'"
            ).fetchone()

        self.assertEqual(admin, ("admin",))
        self.assertEqual(customer, ("1001",))

    def test_deposit_updates_balance_and_records_transaction(self):
        with patch("builtins.input", return_value="250.50"):
            atm.deposit("1001")

        self.assertEqual(self.get_balance(), 50250.5)
        with atm.connect_db() as conn:
            transaction = conn.execute(
                """
                SELECT transaction_type, amount
                FROM transactions
                WHERE account_number = '1001'
                ORDER BY id DESC
                LIMIT 1
                """
            ).fetchone()

        self.assertEqual(transaction, ("DEPOSIT", 250.5))

    def test_withdraw_rejects_insufficient_balance(self):
        with patch("builtins.input", return_value="50001"):
            atm.withdraw("1001")

        self.assertEqual(self.get_balance(), 50000.0)

    def test_transfer_updates_both_accounts_atomically(self):
        with atm.connect_db() as conn:
            conn.execute(
                """
                INSERT INTO customers
                (account_number, name, phone, email, pin, balance)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                ("1002", "Test Customer", "01800000000", "", "5678", 100.0),
            )

        with patch("builtins.input", side_effect=["1002", "500"]):
            atm.transfer("1001")

        self.assertEqual(self.get_balance("1001"), 49500.0)
        self.assertEqual(self.get_balance("1002"), 600.0)

    def test_money_formats_currency(self):
        self.assertEqual(atm.money(1234.5), "৳1,234.50")


if __name__ == "__main__":
    unittest.main()
