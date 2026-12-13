import sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
QUERIES={'total revenue':'SELECT SUM(revenue) AS revenue FROM monthly','monthly profit':'SELECT month,revenue-cost AS profit FROM monthly ORDER BY month','cash trend':'SELECT month,cash FROM monthly ORDER BY month','over budget costs':'SELECT month,cost-budget_cost AS excess FROM monthly WHERE cost>budget_cost'}
def ask(question,d):
    import pandas as pd
    q=question.strip().lower().rstrip('?')
    if q not in QUERIES:
        raise ValueError('Supported questions: '+', '.join(QUERIES))
    with sqlite3.connect(':memory:') as db:
        d.to_sql('monthly',db,index=False)
        db.execute('PRAGMA query_only=ON')
        return pd.read_sql_query(QUERIES[q],db)
