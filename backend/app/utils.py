# utils.py
import pdfplumber
import pandas as pd
import re
from .categorizer import categorize_description

def parse_excel(file_path):
    # read all sheets, stack rows
    df = pd.read_excel(file_path, engine="openpyxl")
    # normalize columns: try to find description & amount columns
    # heuristics
    cols = [c.lower() for c in df.columns]
    desc_col = None
    amount_col = None
    for c in df.columns:
        lc = c.lower()
        if "desc" in lc or "description" in lc or "narration" in lc:
            desc_col = c
        if "amount" in lc or "credit" in lc or "debit" in lc:
            amount_col = c
    if amount_col is None:
        # fallback: pick numeric column
        for c in df.columns:
            if pd.api.types.is_numeric_dtype(df[c]):
                amount_col = c
                break
    if desc_col is None:
        # fallback to any string column
        for c in df.columns:
            if df[c].dtype == object:
                desc_col = c
                break
    rows = []
    if amount_col is None:
        return rows
    for _, r in df.iterrows():
        desc = str(r[desc_col]) if desc_col else ""
        amt = float(r[amount_col]) if not pd.isna(r[amount_col]) else 0.0
        cat = categorize_description(desc)
        # determine type: crude heuristic (positive = credit/income)
        t = "income" if amt > 0 else "expense"
        rows.append({"title": desc[:40], "amount": abs(amt), "type": t, "category": cat})
    return rows

def parse_pdf(file_path):
    rows = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            # heuristics: find lines that contain amounts
            lines = text.split("\n")
            for line in lines:
                # simple regex to find an amount-like token
                m = re.search(r'([A-Za-z0-9\-/\s\,\.\:]+)\s+([0-9\.,]+)$', line.strip())
                if m:
                    desc = m.group(1).strip()
                    amt_str = m.group(2).replace(",", "")
                    try:
                        amt = float(amt_str)
                        cat = categorize_description(desc)
                        t = "income" if amt > 0 else "expense"
                        rows.append({"title": desc[:40], "amount": abs(amt), "type": t, "category": cat})
                    except:
                        continue
    return rows
