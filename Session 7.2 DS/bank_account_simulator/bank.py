
import os
import mysql.connector
from decimal import Decimal, InvalidOperation
from dotenv import load_dotenv

load_dotenv()


class BankAccount:

    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("DB_PASSWORD"),
            database="bank_db"
        )

        self.cursor = self.connection.cursor()

    def create_account(self):
        name = input("Enter account holder name: ").strip()

        if not name:
            print("Name cannot be empty")
            return

        try:
            self.cursor.execute(
                "INSERT INTO accounts (holder_name, balance) VALUES (%s, %s)",
                (name, Decimal("0.00"))
            )

            self.connection.commit()

            print("Account created successfully!")
            print("Account ID:", self.cursor.lastrowid)

        except mysql.connector.Error as error:
            self.connection.rollback()
            print("Database error:", error)

    def view_accounts(self):
        try:
            self.cursor.execute("SELECT * FROM accounts")
            accounts = self.cursor.fetchall()

            if not accounts:
                print("No accounts found")
                return

            print("\nAccount ID | Holder Name | Balance")

            for account in accounts:
                print(account[0], "|", account[1], "|", account[2])

        except mysql.connector.Error as error:
            print("Database error:", error)

    def deposit(self):
        try:
            account_id = int(input("Enter account ID: "))
            amount = Decimal(input("Enter deposit amount: "))

            if not amount.is_finite() or amount <= 0:
                print("Enter a valid positive amount")
                return

            self.cursor.execute(
                """
                UPDATE accounts
                SET balance = balance + %s
                WHERE account_id = %s
                """,
                (amount, account_id)
            )

            if self.cursor.rowcount == 0:
                print("Account not found")
                return

            self.connection.commit()
            print("Amount deposited successfully!")

        except (ValueError, InvalidOperation):
            print("Invalid account ID or amount")

        except mysql.connector.Error as error:
            self.connection.rollback()
            print("Database error:", error)

    def withdraw(self):
        try:
            account_id = int(input("Enter account ID: "))
            amount = Decimal(input("Enter withdrawal amount: "))

            if not amount.is_finite() or amount <= 0:
                print("Enter a valid positive amount")
                return

            self.cursor.execute(
                """
                UPDATE accounts
                SET balance = balance - %s
                WHERE account_id = %s AND balance >= %s
                """,
                (amount, account_id, amount)
            )

            if self.cursor.rowcount == 0:
                self.cursor.execute(
                    "SELECT balance FROM accounts WHERE account_id = %s",
                    (account_id,)
                )

                account = self.cursor.fetchone()

                if account is None:
                    print("Account not found")
                else:
                    print("Insufficient balance")

                return

            self.connection.commit()
            print("Amount withdrawn successfully!")

        except (ValueError, InvalidOperation):
            print("Invalid account ID or amount")

        except mysql.connector.Error as error:
            self.connection.rollback()
            print("Database error:", error)

    def check_balance(self):
        try:
            account_id = int(input("Enter account ID: "))

            self.cursor.execute(
                """
                SELECT holder_name, balance
                FROM accounts
                WHERE account_id = %s
                """,
                (account_id,)
            )

            account = self.cursor.fetchone()

            if account:
                print("Account holder:", account[0])
                print("Available balance:", account[1])
            else:
                print("Account not found")

        except ValueError:
            print("Invalid account ID")

        except mysql.connector.Error as error:
            print("Database error:", error)

    def delete_account(self):
        try:
            account_id = int(input("Enter account ID: "))

            self.cursor.execute(
                "DELETE FROM accounts WHERE account_id = %s",
                (account_id,)
            )

            if self.cursor.rowcount == 0:
                print("Account not found")
                return

            self.connection.commit()
            print("Account deleted successfully!")

        except ValueError:
            print("Invalid account ID")

        except mysql.connector.Error as error:
            self.connection.rollback()
            print("Database error:", error)

    def close(self):
        self.cursor.close()
        self.connection.close()


def main():
    bank = None

    try:
        bank = BankAccount()

        while True:
            print("\n===== BANK ACCOUNT SIMULATOR =====")
            print("1. Create Account")
            print("2. View All Accounts")
            print("3. Deposit Money")
            print("4. Withdraw Money")
            print("5. Check Balance")
            print("6. Delete Account")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                bank.create_account()

            elif choice == "2":
                bank.view_accounts()

            elif choice == "3":
                bank.deposit()

            elif choice == "4":
                bank.withdraw()

            elif choice == "5":
                bank.check_balance()

            elif choice == "6":
                bank.delete_account()

            elif choice == "7":
                print("Thank you for using our bank!")
                break

            else:
                print("Invalid choice! Please try again.")

    except mysql.connector.Error as error:
        print("Could not connect to MySQL:", error)

    finally:
        if bank is not None:
            bank.close()


if __name__ == "__main__":
    main()
