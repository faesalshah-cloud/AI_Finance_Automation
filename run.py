from pathlib import Path
import sqlite3
import pandas as pd
from finance import cfo,mis
from fraud import detect
from invoice import extract
ROOT=Path(__file__).resolve().parent
def run():
    d=pd.read_csv(ROOT/'data/monthly.csv')
    t=pd.read_csv(ROOT/'data/transactions.csv')
    results={'cfo':cfo(d),'mis':mis(d),'fraud':detect(t),'invoice':pd.DataFrame([extract((ROOT/'data/invoices.txt').read_text())])}
    with sqlite3.connect(':memory:') as db:
        d.to_sql('monthly',db,index=False)
        results['sql']=pd.read_sql_query((ROOT/'sql/monthly_kpis.sql').read_text(),db)
    out=ROOT/'outputs'
    out.mkdir(exist_ok=True)
    for name,df in results.items(): df.to_csv(out/(name+'.csv'),index=False)
    return results
if __name__=='__main__': run()
