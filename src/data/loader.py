import pandas as pd

def load_expense_data(path='data/expenses.csv'):
    return pd.read_csv(path)
