# AI_Finance_Automation
AI-powered financial intelligence platform featuring virtual CFO services, automated management reporting, fraud detection, natural language financial analytics and intelligent invoice processing.


## Integrated SME finance demo

Five modules: heuristic Virtual CFO, automated MIS commentary, Isolation Forest transaction anomaly review, allowlisted plain-English financial queries, and text/PDF invoice extraction. Includes 24 monthly records, 240 transactions and one sample invoice, all synthetic INR data.

```bash
pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
streamlit run app.py
```

Optional AI commentary requires OPENAI_API_KEY and optionally OPENAI_MODEL environment variables, plus explicit consent in the app. API usage may cost money. Never commit secrets. Core modules run without an API key. See [security and limitations](SECURITY.md). Deploy app.py on Streamlit Community Cloud for synthetic demonstrations only. GitHub Actions runs seven tests and publishes CSV results.
