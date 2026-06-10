"""
=============================================================
  Personal Finance Tracker
  Author  : Mrityunjay
  Date    : June 2025

            Demonstrates: Functions, Loops, Dicts, Lists,
                          Exception Handling, f-strings
=============================================================
"""

# ─────────────────────────────────────────────
#  SECTION 1 — CURRENCY CONVERTER
#  Concept: Function + return value + round()
# ─────────────────────────────────────────────

def currency_converter(amount: float, rate: float) -> float:
    """
    Convert any currency using a given exchange rate.

    Parameters:
        amount (float): The original amount to convert
        rate   (float): Exchange rate (e.g., 83.50 for USD → INR)

    Returns:
        float: Converted amount rounded to 2 decimal places
    """
    return round(amount * rate, 2)


# ─────────────────────────────────────────────
#  SECTION 2 — EXPENSE LOGGER
#  Concept: Dictionary, for-loop, sum(), f-strings
# ─────────────────────────────────────────────

def log_expenses(expenses: dict) -> None:
    """
    Display all expense categories and calculate total budget.

    Parameters:
        expenses (dict): Category name → amount in ₹
    """
    print("\n  📋 Monthly Expense Breakdown:")
    print("  " + "─" * 32)

    for category, amount in expenses.items():
        # ljust(25) pads the text so amounts align in a neat column
        print(f"  {category.ljust(25)} ₹{amount:,}")

    print("  " + "─" * 32)
    total = sum(expenses.values())
    print(f"  {'TOTAL'.ljust(25)} ₹{total:,}")


# ─────────────────────────────────────────────
#  SECTION 3 — SAVINGS CALCULATOR  (BONUS)
#  Concept: Conditional logic (if/elif/else)
# ─────────────────────────────────────────────

def savings_tip(income: float, total_expense: float) -> str:
    """
    Give a savings health tip based on income vs expenses.

    Parameters:
        income        (float): Monthly income/allowance
        total_expense (float): Total monthly expenditure

    Returns:
        str: A short savings advice message
    """
    savings = income - total_expense
    savings_percent = (savings / income) * 100

    if savings_percent >= 30:
        status = "🟢 Great! You're saving well. Consider investing the surplus."
    elif savings_percent >= 10:
        status = "🟡 Decent. Try to cut one expense category to boost savings."
    else:
        status = "🔴 Warning! Expenses are too high. Review your budget."

    return f"  Savings: ₹{savings:,.2f} ({savings_percent:.1f}% of income)\n  {status}"


# ─────────────────────────────────────────────
#  MAIN PROGRAM
#  Concept: main() pattern, try/except, input()
# ─────────────────────────────────────────────

def main():
    # Banner
    print("\n" + "═" * 52)
    print("   💰  Personal Finance Tracker  |  Python v1.0")
    print("═" * 52)

    # ── Feature 1: Currency Converter ──────────────────
    print("\n  ┌─ Feature 1 : Currency Converter ─────────────┐")

    try:
        usd_input = input("\n  Enter amount in USD ($): ")
        usd_amount = float(usd_input)          # float() converts string → number

        EXCHANGE_RATE = 83.50                  # CONSTANT: USD to INR (June 2025)
        inr_amount = currency_converter(usd_amount, EXCHANGE_RATE)

        print(f"\n  ${usd_amount:,.2f} USD  →  ₹{inr_amount:,} INR")
        print(f"  (Rate used: 1 USD = ₹{EXCHANGE_RATE})")

    except ValueError:
        # ValueError triggers when user types letters instead of a number
        print("  ⚠️  Invalid input! Please enter a number (e.g., 50 or 12.5)")

    # ── Feature 2: Expense Logger ──────────────────────
    print("\n  ┌─ Feature 2 : Monthly Expense Logger ─────────┐")

    # Dictionary: key = category name, value = amount in rupees
    expenses = {
        "Food & Groceries"   : 3000,
        "Internet & Bills"   : 1500,
        "Learning Resources" : 2000,
        "Transport"          : 800,
        "Miscellaneous"      : 700,
    }

    log_expenses(expenses)

    # ── Feature 3: Savings Health Check ───────────────
    print("\n  ┌─ Feature 3 : Savings Health Check ───────────┐")

    try:
        income_input = input("\n  Enter your monthly income/allowance (₹): ")
        monthly_income = float(income_input)

        total_spent = sum(expenses.values())
        tip = savings_tip(monthly_income, total_spent)
        print(f"\n{tip}")

    except ValueError:
        print("  ⚠️  Invalid input! Enter a number for income.")

    # Footer
    print("\n" + "═" * 52)
    print("  Thanks for using Personal Finance Tracker! 🚀")
    print("  GitHub : github.com/mrityunjay")
    print("═" * 52 + "\n")


# ─────────────────────────────────────────────
#  Entry Point Guard
#  This block runs ONLY when you execute this
#  file directly (python tracker.py).
#  It does NOT run if another file imports it.
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()