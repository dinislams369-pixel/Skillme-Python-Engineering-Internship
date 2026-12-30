"""Summarise a CSV of expenses in Indian rupees."""

import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


def load_expenses(path):
    expenses = []
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"date", "category", "description", "amount"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Expected columns: date, category, description, amount")
        for row in reader:
            if any(not (row[key] or "").strip() for key in required):
                raise ValueError(f"Missing value on line {reader.line_num}")
            for key in required:
                row[key] = row[key].strip()
            try:
                day = date.fromisoformat(row["date"])
                if day.isoformat() != row["date"]:
                    raise ValueError
            except ValueError:
                raise ValueError(f"Expected YYYY-MM-DD on line {reader.line_num}") from None
            try:
                amount = Decimal(row["amount"])
                if not amount.is_finite() or amount < 0 or amount != amount.quantize(Decimal("0.01")):
                    raise ValueError
            except (InvalidOperation, ValueError):
                raise ValueError(f"Invalid INR amount on line {reader.line_num}") from None
            row["amount"] = amount
            expenses.append(row)
    return expenses


def total_spent(expenses):
    return sum(row["amount"] for row in expenses)


def grouped_totals(expenses, field):
    totals = {}
    for row in expenses:
        key = row[field]
        if field == "date":
            key = key[:7]  # Keep YYYY-MM from the date.
        totals[key] = totals.get(key, 0) + row["amount"]
    return totals


def totals_by_category(expenses):
    return grouped_totals(expenses, "category")


def biggest_expense(expenses):
    return max(expenses, key=lambda row: row["amount"], default=None)


def show_rows(rows):
    print(f"{'Date':<12} {'Category':<12} {'Description':<22} {'INR':>10}")
    print("-" * 59)
    for row in rows:
        print(f"{row['date']:<12} {row['category']:<12} "
              f"{row['description']:<22} {row['amount']:>10,.2f}")


def show_totals(label, totals):
    total = sum(totals.values())
    print(f"{label:<16} {'INR':>12} {'Share':>8}   Spending share")
    print("-" * 59)
    for key, amount in sorted(totals.items()):
        share = amount / total if total else 0
        bar = "█" * round(share * 20)
        print(f"{key:<16} {amount:>12,.2f} {share:>8.1%}   {bar}")


def main():
    try:
        expenses = load_expenses(DATA_FILE)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load expenses: {error}")
        return

    print("EXPENSE TRACKER  /  INR")
    print(f"{len(expenses)} entries   |   Total spent: INR {total_spent(expenses):,.2f}")
    while True:
        print("\n[1] All expenses   [2] By category   [3] Biggest expense")
        print("[4] Quit           [5] By month")
        try:
            choice = input("Choose 1-5: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        print()
        if choice == "4":
            print("Goodbye!")
            break
        if choice not in ("1", "2", "3", "5"):
            print("Please enter a number from 1 to 5.")
            continue
        if not expenses:
            print("No expenses recorded.")
            continue

        if choice == "1":
            show_rows(expenses)
        elif choice == "2":
            show_totals("Category", totals_by_category(expenses))
        elif choice == "3":
            show_rows([biggest_expense(expenses)])
            continue
        else:
            show_totals("Month", grouped_totals(expenses, "date"))
        print(f"Total spent: INR {total_spent(expenses):,.2f}")


if __name__ == "__main__":
    main()
