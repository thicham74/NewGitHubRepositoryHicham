import logging
import os
import sys
from bank.models import Customer, BankAccount, WithdrawalError
from bank.persistence import DataManager

# 1. SETUP LOGGING
if not os.path.exists('logs'):
    os.makedirs('logs')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/bank.log"),
        logging.StreamHandler(sys.stdout)  # Prints to PyCharm console
    ]
)


def show_menu():
    print("\n--- 2026 OOP BANKING SYSTEM ---")
    print("1. Create New Customer & Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Balance")
    print("5. Exit & Save")
    return input("Select an option: ")


def main():
    customers = []
    # In a full version, we would reconstruct objects from DataManager.load_from_json() here

    active_customer = None
    active_account = None

    while True:
        choice = show_menu()

        try:
            if choice == '1':
                fname = input("Enter First Name: ")
                lname = input("Enter Last Name: ")
                addr = input("Enter Address: ")
                initial = float(input("Enter Initial Deposit: "))

                # Create Objects (OOP)
                active_customer = Customer(fname, lname, addr)
                active_account = BankAccount("Checking", initial)
                active_customer.add_account(active_account)
                customers.append(active_customer)

                print(f"\nSuccess: {active_customer}")
                print(f"Created: {active_account}")

            elif choice == '2':
                if not active_account:
                    print("Error: No active account. Create one first!")
                    continue
                amt = float(input("Enter deposit amount: "))
                active_account.deposit(amt)

            elif choice == '3':
                if not active_account:
                    print("Error: No active account.")
                    continue
                amt = float(input("Enter withdrawal amount: "))
                active_account.withdraw(amt)

            elif choice == '4':
                if active_account:
                    print(f"\nCurrent Balance: ${active_account.balance:,.2f}")
                else:
                    print("No account found.")

            elif choice == '5':
                # Save data to JSON before exiting
                DataManager.save_to_json(customers)
                print("Thank you for using the system. Goodbye!")
                break

            else:
                print("Invalid selection.")

        except ValueError as e:
            logging.error(f"Validation Error: {e}")
            print(f"INPUT ERROR: {e}")
        except WithdrawalError as e:
            logging.warning(f"Transaction Denied: {e}")
            print(f"BANKING ERROR: {e}")
        except Exception as e:
            logging.critical(f"System Failure: {e}")
            print("An unexpected error occurred. See logs for details.")


if __name__ == "__main__":
    main()

