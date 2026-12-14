import pandas as pd

def cfo(d):
    d=d.copy()
    d['profit']=d.revenue-d.cost
    revenue=d.revenue.where(d.revenue.ne(0))
    cost=d.cost.where(d.cost.ne(0))
    liabilities=d.current_liabilities.where(d.current_liabilities.ne(0))
    d['margin']=d.profit.div(revenue)
    d['current_ratio']=(d.cash+d.receivables+d.inventory).div(liabilities)
    d['ccc']=30*(d.receivables.div(revenue)+d.inventory.div(cost)-d.payables.div(cost))
    d['score']=100-30*(d.margin<.15).astype(int)-30*(d.current_ratio<1.2).astype(int)-20*(d.cash<d.cost*.5).astype(int)-20*(d.ccc>45).astype(int)
    valid=d.margin.notna() & d.current_ratio.notna() & d.ccc.notna()
    d.loc[~valid,'score']=float('nan')
    def action(r):
        messages=[msg for flag,msg in [
            (pd.isna(r.margin) or pd.isna(r.current_ratio) or pd.isna(r.ccc),'Validate zero or missing financial denominators'),
            (r.margin<.15,'Review operating costs'),
            (r.current_ratio<1.2,'Review short-term liabilities'),
            (r.cash<r.cost*.5,'Prepare liquidity forecast'),
            (r.ccc>45,'Review collection and inventory cycles')
        ] if flag]
        return '; '.join(messages) or 'Monitor monthly'
    d['action']=d.apply(action,axis=1)
    return d

def mis(d):
    d=d.copy()
    d['revenue_variance']=d.revenue-d.budget_revenue
    d['cost_variance']=d.budget_cost-d.cost
    d['profit_variance']=d.revenue_variance+d.cost_variance
    d['commentary']=d.apply(lambda r:f"Revenue variance INR {r.revenue_variance:,.0f}; cost variance INR {r.cost_variance:,.0f}; profit variance INR {r.profit_variance:,.0f}. Investigate material deviations.",axis=1)
    return d
