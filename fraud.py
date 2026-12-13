import numpy as np
from sklearn.ensemble import IsolationForest
def detect(d):
    d=d.copy()
    x=np.column_stack([np.log1p(d.amount),d.hour])
    model=IsolationForest(contamination=.05,random_state=42)
    d['anomaly']=model.fit_predict(x)==-1
    d['risk_score']=-model.decision_function(x)
    d['duplicate']=d.duplicated(['vendor','invoice'],keep=False)
    d['review']=d.anomaly|d.duplicate
    return d.sort_values('risk_score',ascending=False)
