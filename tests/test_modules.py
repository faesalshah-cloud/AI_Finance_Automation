import unittest
import pandas as pd
import numpy as np
from run import run,ROOT
from query import ask
from invoice import extract
from llm import summarize_synthetic_metrics
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=run()
    def test_cfo(self): self.assertTrue(self.r['cfo'].score.between(0,100).all())
    def test_mis(self):
        d=self.r['mis']
        np.testing.assert_allclose(d.profit_variance,d.revenue_variance+d.cost_variance)
    def test_fraud(self):
        d=self.r['fraud']
        self.assertTrue(d.duplicate.any())
        self.assertTrue(d[d.duplicate].review.all())
    def test_invoice(self):
        self.assertTrue(self.r['invoice'].arithmetic_valid.iloc[0])
        self.assertFalse(extract('Total: 5')['arithmetic_valid'])
    def test_query(self):
        d=pd.read_csv(ROOT/'data/monthly.csv')
        self.assertAlmostEqual(ask('total revenue',d).revenue.iloc[0],d.revenue.sum())
        with self.assertRaises(ValueError): ask('DROP TABLE monthly',d)
    def test_consent(self):
        with self.assertRaises(ValueError): summarize_synthetic_metrics({},False)
    def test_sql(self):
        np.testing.assert_allclose(self.r['sql'].profit,self.r['cfo'].profit)

    def test_cfo_zero_denominators(self):
        d=pd.DataFrame([{
            'revenue':0.0,'cost':0.0,'cash':100.0,'receivables':20.0,
            'inventory':10.0,'current_liabilities':0.0,'payables':5.0
        }])
        from finance import cfo
        row=cfo(d).iloc[0]
        self.assertTrue(pd.isna(row.margin))
        self.assertTrue(pd.isna(row.current_ratio))
        self.assertTrue(pd.isna(row.ccc))
        self.assertTrue(pd.isna(row.score))
        self.assertIn('Validate zero or missing financial denominators',row.action)

    def test_cfo_valid_denominators(self):
        d=pd.DataFrame([{
            'revenue':200.0,'cost':100.0,'cash':100.0,'receivables':20.0,
            'inventory':10.0,'current_liabilities':50.0,'payables':15.0
        }])
        from finance import cfo
        row=cfo(d).iloc[0]
        self.assertTrue(pd.notna(row.margin))
        self.assertTrue(pd.notna(row.current_ratio))
        self.assertTrue(pd.notna(row.ccc))
        self.assertTrue(pd.notna(row.score))
