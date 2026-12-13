# Streamlit Community Cloud deployment

1. Sign in at https://share.streamlit.io/ and authorize GitHub access.
2. Create an app from repository `faesalshah-cloud/AI_Finance_Automation`, branch `main`, entry point `app.py`.
3. Choose Python 3.11 in advanced settings (matches CI). Proposed subdomain: `shah-ai-finance` (availability unverified).
4. Deploy and inspect hosting logs. Test every module, scenario selector and CSV download before sharing.

Dependencies install from requirements.txt. Generated datasets are synthetic and cached. No external database required. Public demo only; do not upload confidential information. Leave ENABLE_PUBLIC_AI unset and do not configure an API key for public hosting. Use fictional PDF invoices only.

CI includes financial regression tests, dashboard smoke tests and strict pip-audit. Hosting uses independently resolved dependencies; inspect hosting logs and verify deployed behavior. Rollback via GitHub revert of the affected commit. Proposed URL is not a verified live endpoint.
