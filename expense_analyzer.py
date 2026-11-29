import csv
import calendar
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
EXPENSE_FILE = BASE_DIR / "expenses.csv"
BUDGET_FILE = BASE_DIR / "budgets.csv"
REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = BASE_DIR / "charts"


def ensure_files():
    REPORT_DIR.mkdir(exist_ok=True)
    CHART_DIR.mkdir(exist_ok=True)

    if not EXPENSE_FILE.exists():
        with EXPENSE_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "type", "category", "description", "amount"])

    if not BUDGET_FILE.exists():
        with BUDGET_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["category", "limit"])


def load_transactions():
    transactions = []
    if not EXPENSE_FILE.exists():
        return transactions

    with EXPENSE_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                amount = float(row["amount"])
                datetime.strptime(row["date"], "%Y-%m-%d")
                if row["type"] not in ("income", "expense"):
                    continue
                transactions.append({
                    "date": row["date"],
                    "type": row["type"].lower(),
                    "category": row["category"].strip(),
                    "description": row["description"].strip(),
                    "amount": amount
                })
            except (KeyError, TypeError, ValueError):
                continue
    return transactions


def load_budgets():
    budgets = {}
    if not BUDGET_FILE.exists():
        return budgets

    with BUDGET_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                category = row["category"].strip()
                limit = float(row["limit"])
                if category and limit >= 0:
                    budgets[category] = limit
            except (KeyError, TypeError, ValueError):
                continue
    return budgets


def save_transaction(transaction):
    with EXPENSE_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            transaction["date"],
            transaction["type"],
            transaction["category"],
            transaction["description"],
            f'{transaction["amount"]:.2f}'
        ])


def save_budgets(budgets):
    with BUDGET_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "limit"])
        for category, limit in sorted(budgets.items()):
            writer.writerow([category, f"{limit:.2f}"])


def get_month(message):
    while True:
        value = input(message).strip()
        try:
            datetime.strptime(value, "%Y-%m")
            return value
        except ValueError:
            print("Invalid month. Enter the month as YYYY-MM, for example 2026-09.")


def get_date(message):
    while True:
        value = input(message).strip()
        try:
            parsed = datetime.strptime(value, "%Y-%m-%d")
            if parsed.year < 2000:
                print("Year must be 2000 or later.")
                continue
            return value
        except ValueError:
            print("Invalid date. Enter a date as YYYY-MM-DD.")


def get_amount(message):
    while True:
        try:
            amount = float(input(message).strip())
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Invalid amount. Enter a number, for example 250.50.")


def get_choice():
    while True:
        choice = input("Enter your choice: ").strip()
        if choice in {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}:
            return choice
        print("Invalid choice. Select a number from 0 to 9.")


def transactions_for_month(transactions, month):
    return [item for item in transactions if item["date"].startswith(month)]


def monthly_summary(transactions, month):
    month_transactions = transactions_for_month(transactions, month)
    income = sum(item["amount"] for item in month_transactions if item["type"] == "income")
    expenses = sum(item["amount"] for item in month_transactions if item["type"] == "expense")
    savings = income - expenses
    savings_rate = (savings / income * 100) if income > 0 else 0
    year, month_number = (int(part) for part in month.split("-"))
    days = calendar.monthrange(year, month_number)[1]
    average_daily = expenses / days

    return {
        "income": income,
        "expenses": expenses,
        "savings": savings,
        "savings_rate": savings_rate,
        "average_daily": average_daily,
        "days": days
    }


def category_analysis(transactions, month):
    totals = {}
    for item in transactions_for_month(transactions, month):
        if item["type"] == "expense":
            category = item["category"] or "Other"
            totals[category] = totals.get(category, 0) + item["amount"]

    ranking = sorted(totals.items(), key=lambda pair: pair[1], reverse=True)
    total_expense = sum(totals.values())
    return ranking, total_expense


def get_alert(percent_used):
    if percent_used <= 70:
        return "SAFE", "You are within a comfortable spending range."
    if percent_used <= 90:
        return "CAUTION", "Keep checking spending to avoid crossing the limit."
    if percent_used <= 100:
        return "WARNING", "You are close to the limit. Reduce optional purchases."
    return "EXCEEDED", "Your limit is exceeded. Pause non-essential spending."


def budget_check(transactions, budgets, month):
    ranking, _ = category_analysis(transactions, month)
    spent_by_category = dict(ranking)
    results = []

    for category in sorted(budgets):
        spent = spent_by_category.get(category, 0)
        limit = budgets[category]
        percent = (spent / limit * 100) if limit > 0 else 0
        status, advice = get_alert(percent)
        results.append({
            "category": category,
            "spent": spent,
            "limit": limit,
            "percent": percent,
            "status": status,
            "advice": advice
        })
    return results


def add_transaction():
    print("\n-- Add Transaction --")
    date = get_date("Date (YYYY-MM-DD): ")
    while True:
        transaction_type = input("Type (income/expense): ").strip().lower()
        if transaction_type in ("income", "expense"):
            break
        print("Invalid type. Enter income or expense.")
    category = input("Category (for example Food, Travel, Salary): ").strip()
    if not category:
        category = "Other"
    description = input("Description: ").strip()
    if not description:
        description = "Not specified"
    amount = get_amount("Amount: ")

    transaction = {
        "date": date,
        "type": transaction_type,
        "category": category,
        "description": description,
        "amount": amount
    }
    save_transaction(transaction)
    print("Transaction saved successfully.")


def set_budget():
    print("\n-- Set Category Budget --")
    category = input("Category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    limit = get_amount("Monthly limit: ")
    budgets = load_budgets()
    budgets[category] = limit
    save_budgets(budgets)
    print(f"Budget for {category} saved as Rs. {limit:.2f}.")


def view_transactions():
    month = get_month("\nMonth (YYYY-MM): ")
    transactions = load_transactions()
    month_items = sorted(
        transactions_for_month(transactions, month),
        key=lambda item: item["date"]
    )
    if not month_items:
        print("No transactions found for this month.")
        return

    print(f"\nTransactions for {month}")
    print("-" * 75)
    print(f"{'Date':12}{'Type':10}{'Category':16}{'Amount':12}{'Description'}")
    for item in month_items:
        print(
            f'{item["date"]:12}{item["type"]:10}{item["category"]:16}'
            f'{item["amount"]:12.2f}{item["description"]}'
        )


def show_monthly_summary():
    month = get_month("\nMonth (YYYY-MM): ")
    summary = monthly_summary(load_transactions(), month)
    print(f"\nMONTHLY SUMMARY - {month}")
    print("-" * 35)
    print(f"Total Income       : Rs. {summary['income']:.2f}")
    print(f"Total Expenses     : Rs. {summary['expenses']:.2f}")
    print(f"Net Savings        : Rs. {summary['savings']:.2f}")
    print(f"Savings Rate       : {summary['savings_rate']:.2f}%")
    print(f"Average Daily Spend: Rs. {summary['average_daily']:.2f}")


def show_category_analysis():
    month = get_month("\nMonth (YYYY-MM): ")
    ranking, total_expense = category_analysis(load_transactions(), month)
    print(f"\nCATEGORY ANALYSIS - {month}")
    print("-" * 55)

    if not ranking:
        print("No expense transactions found for this month.")
        return

    print(f"{'Rank':5}{'Category':18}{'Amount':14}{'Share'}")
    for rank, (category, amount) in enumerate(ranking, start=1):
        share = (amount / total_expense * 100) if total_expense else 0
        print(f"{rank:<5}{category:18}{amount:14.2f}{share:8.2f}%")

    top_category, top_amount = ranking[0]
    top_share = top_amount / total_expense * 100
    print(f"\nHighest spending category: {top_category}")
    print(f"It accounts for {top_share:.2f}% of total expenses.")


def show_budget_check():
    month = get_month("\nMonth (YYYY-MM): ")
    budgets = load_budgets()
    if not budgets:
        print("No budgets set. Use option 6 to set a budget.")
        return

    results = budget_check(load_transactions(), budgets, month)
    print(f"\nBUDGET CHECK - {month}")
    print("-" * 85)
    print(f"{'Category':16}{'Spent':12}{'Limit':12}{'Used':10}{'Status':12}{'Advice'}")
    for result in results:
        print(
            f'{result["category"]:16}{result["spent"]:12.2f}{result["limit"]:12.2f}'
            f'{result["percent"]:9.2f}%{result["status"]:12}{result["advice"]}'
        )


def compare_months():
    print("\n-- Month Comparison --")
    month_one = get_month("First month (YYYY-MM): ")
    month_two = get_month("Second month (YYYY-MM): ")
    transactions = load_transactions()
    summary_one = monthly_summary(transactions, month_one)
    summary_two = monthly_summary(transactions, month_two)

    change = summary_two["expenses"] - summary_one["expenses"]
    percent = ((change / summary_one["expenses"]) * 100) if summary_one["expenses"] else 0
    if change > 0:
        trend = "UP"
    elif change < 0:
        trend = "DOWN"
    else:
        trend = "SAME"

    print(f"\nExpense comparison: {month_one} -> {month_two}")
    print(f"{month_one}: Rs. {summary_one['expenses']:.2f}")
    print(f"{month_two}: Rs. {summary_two['expenses']:.2f}")
    print(f"Change: Rs. {change:.2f} ({abs(percent):.2f}%)")
    print(f"Trend: {trend}")


def generate_report():
    month = get_month("\nMonth (YYYY-MM): ")
    transactions = load_transactions()
    summary = monthly_summary(transactions, month)
    ranking, total_expense = category_analysis(transactions, month)
    budgets = load_budgets()
    budget_results = budget_check(transactions, budgets, month)

    lines = [
        f"PERSONAL EXPENSE AND BUDGET REPORT - {month}",
        "=" * 55,
        "",
        "MONTHLY SUMMARY",
        f"Total Income: Rs. {summary['income']:.2f}",
        f"Total Expenses: Rs. {summary['expenses']:.2f}",
        f"Net Savings: Rs. {summary['savings']:.2f}",
        f"Savings Rate: {summary['savings_rate']:.2f}%",
        f"Average Daily Spending: Rs. {summary['average_daily']:.2f}",
        "",
        "CATEGORY RANKING",
    ]

    if ranking:
        for rank, (category, amount) in enumerate(ranking, start=1):
            share = (amount / total_expense * 100) if total_expense else 0
            lines.append(f"{rank}. {category}: Rs. {amount:.2f} ({share:.2f}%)")
    else:
        lines.append("No expense transactions found.")

    if budget_results:
        lines.extend(["", "BUDGET ALERTS"])
        for result in budget_results:
            lines.append(
                f"{result['category']}: {result['status']} "
                f"- {result['percent']:.2f}% used. {result['advice']}"
            )

    report_path = REPORT_DIR / f"monthly_report_{month}.txt"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report saved to: {report_path}")


def draw_spending_chart():
    month = get_month("\nMonth (YYYY-MM): ")
    ranking, _ = category_analysis(load_transactions(), month)
    budgets = load_budgets()

    if not ranking:
        print("No expense data found for this month.")
        return

    categories = [item[0] for item in ranking]
    spending = [item[1] for item in ranking]
    limits = [budgets.get(category, 0) for category in categories]

    x_positions = range(len(categories))
    plt.figure(figsize=(10, 6))
    plt.bar(x_positions, spending, width=0.4, label="Spent")
    plt.bar(
        [position + 0.4 for position in x_positions],
        limits,
        width=0.4,
        label="Budget"
    )
    plt.xticks(
        [position + 0.2 for position in x_positions],
        categories,
        rotation=30,
        ha="right"
    )
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs.)")
    plt.title(f"Spending vs Budget - {month}")
    plt.legend()
    plt.tight_layout()

    chart_path = CHART_DIR / f"spending_vs_budget_{month}.png"
    plt.savefig(chart_path)
    plt.close()
    print(f"Chart saved to: {chart_path}")


def show_menu():
    print("\nPERSONAL EXPENSE AND BUDGET ANALYZER")
    print("=" * 42)
    print("1. Add transaction")
    print("2. View transactions")
    print("3. Monthly summary")
    print("4. Category analysis")
    print("5. Budget check and alerts")
    print("6. Set category budget")
    print("7. Compare two months")
    print("8. Generate text report")
    print("9. Draw spending chart")
    print("0. Exit")


def main():
    ensure_files()
    print("Welcome! Your data is stored in local CSV files.")

    while True:
        show_menu()
        choice = get_choice()

        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            show_monthly_summary()
        elif choice == "4":
            show_category_analysis()
        elif choice == "5":
            show_budget_check()
        elif choice == "6":
            set_budget()
        elif choice == "7":
            compare_months()
        elif choice == "8":
            generate_report()
        elif choice == "9":
            draw_spending_chart()
        else:
            print("Thank you for using Personal Expense and Budget Analyzer.")
            break


if __name__ == "__main__":
    main()
