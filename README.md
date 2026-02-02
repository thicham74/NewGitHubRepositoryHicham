# 2026 OOP Banking System

A professional, object-oriented banking simulation built with Python. This system manages customer entities, various bank accounts, and persistent data storage while adhering to PEP-8 standards.

## Project Overview
This project simulates a real-world banking environment using Python's Object-Oriented Programming (OOP) features. It allows for the creation of customers, management of account balances, and provides a robust transaction logging system.

## Key Features
- **Encapsulation:** Uses protected attributes (`_balance`) to ensure data integrity.
- **Properties:** Implements `@property` for secure, read-only access to account balances.
- **Custom Exception Handling:** Includes specific error types like `WithdrawalError` to manage overdrafts gracefully.
- **Persistence:** Automatically saves customer and account data to a `data.json` file upon exit.
- **Logging:** All actions are tracked in `logs/bank.log` and displayed in the console for real-time monitoring.

## Directory Structure
- `bank/`: Contains the core logic and models.
    - `models.py`: Defines the `Customer` and `BankAccount` classes.
    - `persistence.py`: Handles saving and loading data to JSON.
- `logs/`: Stores the execution history and error logs.
- `main.py`: The command-line interface and entry point for the application.

## How to Run
1. Open your terminal or PyCharm.
2. Ensure you have Python 3.10+ installed.
3. Run the application:
   ```bash
   python main.py
