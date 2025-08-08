import pandas as pd

def analyze_expenses(df):
    total = df['amount'].sum()
    categories = df.groupby('category')['amount'].sum().to_dict()
    return {
        'total_spent': total,
        'by_category': categories
    }

def generate_plan(total_spent, income):
    savings_goal = income * 0.2
    if total_spent > income * 0.8:
        advice = "Reduce spending by 10% to meet your savings target."
    else:
        advice = "You're on track with your financial goals."
    return {
        'savings_goal': savings_goal,
        'advice': advice
    }
