from flask import Blueprint, render_template, request, redirect, url_for, flash
import uuid
from app.models.account import Account, AccountType, AccountStatus
from app.database.account_repository import AccountRepository
from app.services.transaction_service import TransactionService
from datetime import datetime
from app.database.transaction_repository import TransactionRepository

banking_bp= Blueprint(
    "banking",
    __name__,
    template_folder= "templates",
    static_folder= "static",
    static_url_path="/banking-static"
)
@banking_bp.route("/")
def home():
    return render_template("index.html")

@banking_bp.route("/create-account", methods=["GET", "POST"])
def create_account():
    if request.method== "POST":
        try:
            customer_name= request.form.get("customer_name", "").strip()
            account_type_value= request.form.get("account_type")
            initial_balance= request.form.get("initial_balance")
            
            if not customer_name or not account_type_value or not initial_balance:
                flash("Please fill all fields.", "error")
                return redirect(url_for("banking.create_account"))
            account_type= AccountType(account_type_value)
            account_id= "ACC" + uuid.uuid4().hex[:8].upper()
            account= Account(
                account_id,
                customer_name,
                account_type,
                initial_balance
            )
            repository= AccountRepository()
            repository.save(account)

            flash(f"Account created successfully! Account ID: {account_id}", "success")
            return redirect(url_for("banking.home"))
        except(ValueError, TypeError) as error:
            flash(str(error), "error")
            return redirect(url_for("banking.create_account"))
    return render_template("create_account.html")

@banking_bp.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method=="POST":
        try:
            account_id= request.form.get("account_id", "").strip()
            amount=request.form.get("amount", "").strip()
            if not account_id or not amount:
                flash("Please fill all fields", "error")
                return redirect(url_for("banking_deposit"))
            account_repository= AccountRepository()
            saved_account= account_repository.get_by_id(account_id)
            if saved_account is None:
                raise ValueError("Account not found")
            account= Account(
                saved_account["account_id"],
                saved_account["account_holder"],
                AccountType(saved_account["account_type"]),
                saved_account["balance"]
            )
            account.status= AccountStatus(saved_account["status"])
            service= TransactionService()
            service.deposit(account, amount)
            account_repository.save(account)
            flash(f"Deposit successfully! New balance: {account.balance}", "success")
            return redirect(url_for("banking.home"))
        except(ValueError, TypeError) as error:
            flash(str(error), "error")
            return redirect(url_for("banking.deposit"))
    return render_template("deposit.html")


@banking_bp.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        try:
            account_id = request.form.get("account_id", "").strip()
            amount = request.form.get("amount", "").strip()

            if not account_id or not amount:
                flash("Please fill all fields.", "error")
                return redirect(url_for("banking.withdraw"))

            account_repository = AccountRepository()
            saved_account = account_repository.get_by_id(account_id)

            if saved_account is None:
                raise ValueError("Account not found")

            account = Account(
                saved_account["account_id"],
                saved_account["account_holder"],
                AccountType(saved_account["account_type"]),
                saved_account["balance"]
            )
            account.status = AccountStatus(saved_account["status"])

            service = TransactionService()
            service.withdraw(account, amount)

            account_repository.save(account)

            flash(f"Withdrawal successful! New balance: {account.balance}", "success")
            return redirect(url_for("banking.home"))

        except (ValueError, TypeError) as error:
            flash(str(error), "error")
            return redirect(url_for("banking.withdraw"))

    return render_template("withdraw.html")

@banking_bp.route("/transfer", methods=["GET", "POST"])
def transfer():
    if request.method == "POST":
        try:
            sender_id = request.form.get("sender_id", "").strip()
            receiver_id = request.form.get("receiver_id", "").strip()
            amount = request.form.get("amount", "").strip()

            repository = AccountRepository()
            sender_data = repository.get_by_id(sender_id)
            receiver_data = repository.get_by_id(receiver_id)

            if not sender_data or not receiver_data:
                raise ValueError("Sender or receiver account not found.")

            sender = Account(
                sender_data["account_id"],
                sender_data["account_holder"],
                AccountType(sender_data["account_type"]),
                sender_data["balance"]
            )
            sender.status = AccountStatus(sender_data["status"])

            receiver = Account(
                receiver_data["account_id"],
                receiver_data["account_holder"],
                AccountType(receiver_data["account_type"]),
                receiver_data["balance"]
            )
            receiver.status = AccountStatus(receiver_data["status"])

            service = TransactionService()
            service.transfer(sender, receiver, amount)

            repository.save(sender)
            repository.save(receiver)

            flash("Money transferred successfully!", "success")
            return redirect(url_for("banking.home"))

        except (ValueError, TypeError) as error:
            flash(str(error), "error")
            return redirect(url_for("banking.transfer"))

    return render_template("transfer.html")


@banking_bp.route("/history", methods=["GET", "POST"])
def history():
    transactions = []

    if request.method == "POST":
        account_id = request.form.get("account_id", "").strip()

        if not account_id:
            flash("Please enter Account ID.", "error")
        else:
            account_repository = AccountRepository()
            if account_repository.get_by_id(account_id) is None:
                flash("Account not found.", "error")
            else:
                repository = TransactionRepository()
                transactions = repository.get_by_account_id(account_id)

    return render_template("history.html", transactions=transactions)


@banking_bp.route("/manage-account", methods=["GET", "POST"])
def manage_account():
    if request.method == "POST":
        try:
            account_id = request.form.get("account_id", "").strip()
            action = request.form.get("action", "")

            repository = AccountRepository()
            saved_account = repository.get_by_id(account_id)

            if not saved_account:
                raise ValueError("Account not found")

            account = Account(
                saved_account["account_id"],
                saved_account["account_holder"],
                AccountType(saved_account["account_type"]),
                saved_account["balance"]
            )
            account.status = AccountStatus(saved_account["status"])

            service = TransactionService()

            if action == "freeze":
                service.freeze_account(account)
            elif action == "unfreeze":
                service.unfreeze_account(account)
            elif action == "close":
                service.close_account(account)
            else:
                raise ValueError("Invalid action")

            repository.save(account)

            flash(
                f"Account {action} successful! Status: {account.status.value}",
                "success"
            )

        except (ValueError, TypeError) as error:
            flash(str(error), "error")

        return redirect(url_for("banking.manage_account"))

    return render_template("manage_account.html")
