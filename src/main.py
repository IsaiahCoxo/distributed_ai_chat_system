from src.data.loader import load_expense_data
from src.advisor.planner import analyze_expenses, generate_plan
from src.ai.llm_advisor import get_advice_from_llm
import json

def run_advisor(income):
    df = load_expense_data()
    summary = analyze_expenses(df)
    plan = generate_plan(summary['total_spent'], income)
    llm_advice = get_advice_from_llm(json.dumps(summary))
    return {**summary, **plan, 'ai_advice': llm_advice}

if __name__ == "__main__":
    result = run_advisor(income=5000)
    print(result)
