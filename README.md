# Bank ATM Management System

A command-line ATM and banking management system built with Python and SQLite.
It includes admin account management, customer self-service operations, persistent
transactions, and a demo dataset for quick evaluation.

## Features

- Admin and customer login
- Add, update, view, and delete customers
- Balance inquiries
- Deposits and withdrawals
- Atomic fund transfers
- Mini statements and transaction reports
- PIN changes
- SQLite persistence
- Configurable database path

## Requirements

- Python 3.9 or newer

No third-party Python packages are required.

## Quick Start

```bash
python3 atm_management_system.py
```

The database is created automatically at `atm_management.db`.

To use a database in another location:

```bash
python3 atm_management_system.py --db /path/to/atm_management.db
```

## Demo Accounts

| Role | Username / Account | Password / PIN |
|---|---|---|
| Admin | `admin` | `admin123` |
| Customer | `1001` | `1234` |

Demo credentials are for local evaluation only. Change them before real use.

## Run Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project Files

- `atm_management_system.py` - CLI application
- `KX5_BANK_ATM_Management_System.py` - optional standalone Tkinter interface
- `tests/` - automated unit tests

## Security Notice

This is an educational/local application. It stores demo credentials directly in
SQLite and is not intended for production banking use without password/PIN hashing,
access controls, audit logging, encryption, and a review by a security professional.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
