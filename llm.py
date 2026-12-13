import os
def summarize_synthetic_metrics(metrics,consent=False):
    if not consent: raise ValueError('Explicit consent required for external API')
    from openai import OpenAI
    # Only allow predefined numeric aggregate metrics, never raw records.
    allowed={'revenue_variance','cost_variance','profit_variance'}
    if set(metrics)-allowed or not all(type(v) in (int,float) for v in metrics.values()):
        raise ValueError('Only numeric aggregate metrics accepted')
    client=OpenAI(api_key=os.environ['OPENAI_API_KEY'],timeout=20,max_retries=0)
    return client.responses.create(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),input='Explain these illustrative INR variances without inventing causes: '+str(metrics),max_output_tokens=300).output_text
