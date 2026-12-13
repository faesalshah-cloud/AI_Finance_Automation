import streamlit as st
import pandas as pd
from run import run,ROOT
from query import ask,QUERIES
from invoice import extract,pdf_text
from llm import summarize_synthetic_metrics
st.set_page_config(page_title="AI Finance Intelligence", layout="wide", initial_sidebar_state="expanded")
st.title("AI Finance Intelligence")
st.sidebar.caption("Shah Faisal | Finance & Analytics | Portfolio demonstration")
st.sidebar.markdown("[Source code](https://github.com/faesalshah-cloud/AI_Finance_Automation)")
st.sidebar.info("Synthetic data only. Not financial advice or a production client system.")
st.caption('Synthetic data • INR • Human review required')
@st.cache_data(max_entries=1, show_spinner='Preparing financial datasets...')
def load(): return run()
r=load()
page=st.sidebar.radio('Module',['Virtual CFO','MIS reporting','Fraud review','Financial questions','Invoice processing'])
if page=='Virtual CFO':
    d=r['cfo']
    st.metric('Latest illustrative health score',int(d.score.iloc[-1]))
    st.line_chart(d.set_index('month')[['revenue','profit','cash']])
    st.dataframe(d)
elif page=='MIS reporting':
    d=r['mis']
    st.bar_chart(d.set_index('month')[['revenue_variance','cost_variance','profit_variance']])
    st.dataframe(d)
    import os
    enabled=os.getenv('ENABLE_PUBLIC_AI','').lower()=='true'
    consent=st.checkbox('Send latest synthetic aggregate variances to OpenAI (may incur API charges)')
    if not enabled: st.caption('External AI requests are disabled in the public demo by default.')
    if st.button('Generate optional AI commentary',disabled=not (consent and enabled)):
        try: st.write(summarize_synthetic_metrics({k:float(d[k].iloc[-1]) for k in ['revenue_variance','cost_variance','profit_variance']},consent))
        except Exception: st.error('AI request failed; check API configuration.')
elif page=='Fraud review':
    d=r['fraud']
    st.metric('Transactions requiring review',int(d.review.sum()))
    st.dataframe(d[d.review])
    st.caption('Flags are not evidence of fraud.')
elif page=='Financial questions':
    q=st.selectbox('Ask a supported question',list(QUERIES))
    d=ask(q,pd.read_csv(ROOT/'data/monthly.csv'))
    st.dataframe(d)
else:
    st.caption('Public demo: use fictional invoices only. Never upload confidential or personal data.')
    upload=st.file_uploader('Optional synthetic text-based PDF invoice',type=['pdf'])
    try:
        text=pdf_text(upload.getvalue()) if upload else (ROOT/'data/invoices.txt').read_text()
        d=pd.DataFrame([extract(text)])
        st.dataframe(d)
        st.caption('Format and arithmetic checks only; verify supplier and duplicates manually.')
    except Exception: st.error('Unable to process PDF. Use a text-based invoice.'); st.stop()
st.download_button('Download CSV',d.to_csv(index=False),'analysis.csv')
