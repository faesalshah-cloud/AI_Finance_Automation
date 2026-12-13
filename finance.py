import pandas as pd
def cfo(d):
    d=d.copy()
    d['profit']=d.revenue-d.cost
    d['margin']=d.profit/d.revenue
    d['current_ratio']=(d.cash+d.receivables+d.inventory)/d.current_liabilities
    d['ccc']=30*(d.receivables/d.revenue+d.inventory/d.cost-d.payables/d.cost)
    d['score']=100-30*(d.margin<.15).astype(int)-30*(d.current_ratio<1.2).astype(int)-20*(d.cash<d.cost*.5).astype(int)-20*(d.ccc>45).astype(int)
    d['action']=d.apply(lambda r: '; '.join([msg for flag,msg in [(r.margin<.15,'Review operating costs'),(r.current_ratio<1.2,'Review short-term liabilities'),(r.cash<r.cost*.5,'Prepare liquidity forecast'),(r.ccc>45,'Review collection and inventory cycles')] if flag]) or 'Monitor monthly',axis=1)
    return d

def mis(d):
    d=d.copy()
    d['revenue_variance']=d.revenue-d.budget_revenue
    d['cost_variance']=d.budget_cost-d.cost
    d['profit_variance']=d.revenue_variance+d.cost_variance
    d['commentary']=d.apply(lambda r:f"Revenue variance INR {r.revenue_variance:,.0f}; cost variance INR {r.cost_variance:,.0f}; profit variance INR {r.profit_variance:,.0f}. Investigate material deviations.",axis=1)
    return d
