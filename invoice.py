import re
from decimal import Decimal
def extract(text):
    fields={}
    for name in ['Vendor','Invoice','GSTIN','Taxable','GST','Total']:
        m=re.search(r'^'+name+r':\s*([^\n]+)',text,re.M|re.I)
        fields[name]=m.group(1).strip() if m else ''
    try:
        amounts=[Decimal(fields[k]) for k in ('Taxable','GST','Total')]
        valid=all(v.is_finite() and v>=0 for v in amounts) and abs(amounts[0]+amounts[1]-amounts[2])<=Decimal('.01')
    except Exception:
        valid=False
    fields['arithmetic_valid']=valid
    fields['gstin_format_valid']=bool(re.fullmatch(r'[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][A-Z0-9]Z[A-Z0-9]',fields['GSTIN']))
    fields['review_required']=True
    return fields
def pdf_text(data):
    import fitz
    if len(data)>5_000_000: raise ValueError('PDF exceeds 5 MB')
    with fitz.open(stream=data,filetype='pdf') as doc:
        if len(doc)>20: raise ValueError('PDF exceeds 20 pages')
        return '\n'.join(p.get_text() for p in doc)
