from src.advisor.planner import analyze_expenses, generate_plan
import pandas as pd

def test_analyze():
    df = pd.DataFrame({'amount': [100, 200], 'category': ['food', 'transport']})
    summary = analyze_expenses(df)
    assert summary['total_spent'] == 300
    assert 'food' in summary['by_category']

def test_generate_plan():
    plan = generate_plan(4000, 5000)
    assert 'savings_goal' in plan
