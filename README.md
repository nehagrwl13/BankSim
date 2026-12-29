# 🏦 BankSim – Banking Management System

BankSim is a Python-based banking system simulation designed to manage bank accounts and financial transactions while enforcing essential banking rules and validations.

It provides core banking operations such as account creation, deposits, withdrawals, fund transfers, and transaction tracking using an SQLite database.

## ✨ Features

- Savings and Current Account Management
- Deposit and Withdrawal
- Fund Transfer Between Accounts
- Minimum Balance Validation
- Daily Withdrawal Limit
- Freeze and Unfreeze Accounts
- Account Closure
- Transaction History
- Bank Statements
- SQLite Database Integration
- Automated Testing Using Pytest

## 🛠️ Technologies Used

- **Python** – Core application logic
- **SQLite** – Database management
- **Pytest** – Automated testing
- **Decimal Module** – Accurate financial calculations
- **Flask** – Web dashboard interface

## 📁 Project Structure

```text
BankSim/
│
├── app/
│   ├── models/
│   │   ├── Account, Money and Transaction Models
│   │
│   ├── services/
│   │   ├── Banking Business Logic
│   │   └── routes/
│   │       ├── templates/
│   │       └── static/
│   │
│   └── database/
│       ├── Database Connection
│       └── Repositories
│
├── tests/
│   └── Automated Test Cases
│
├── requirements.txt
└── run.py
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/nehagrwl13/BankSim.git
```

**2. Navigate to the project directory**

```bash
cd BankSim
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python run.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## 🧪 Run Automated Tests

Execute the following command:

```bash
python -m pytest -v
```

## 📌 Project Status

BankSim is a functional banking system simulation with SQLite database integration, banking operations, and an interactive web dashboard.

Automated testing is included using Pytest.

## 👩‍💻 Author

**Neha Agrawal**

