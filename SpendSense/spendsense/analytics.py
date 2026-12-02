from spendsense.models import BudgetWallet, Expense, Transaction

def get_expenses_only(wallet: BudgetWallet) -> list[Expense]:

    transactions = wallet.transactions
    expenses = list(filter(lambda tra: isinstance(tra,Expense),transactions))

    return expenses
def get_unique_expense_categories(wallet: BudgetWallet) -> list[str]:

    uniques = {tx.category for tx in wallet.transactions if isinstance(tx,Expense)}
    return sorted(uniques)

def get_spending_by_category(wallet: BudgetWallet) -> dict[str, float]:

    expenses = get_expenses_only(wallet)
    categories = x
