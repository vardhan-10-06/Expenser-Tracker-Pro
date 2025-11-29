# categorizer.py
import re

CATEGORY_KEYWORDS = {
    "Salary": ["salary", "payroll", "ctc", "salary credit"],
    "Food": ["restaurant", "swiggy", "zomato", "cafe", "dine", "food"],
    "Groceries": ["grocery", "bigbasket", "groceries", "supermarket"],
    "Transport": ["uber", "ola", "taxi", "bus", "metro", "fuel", "petrol"],
    "Shopping": ["amazon", "flipkart", "myntra", "shopping", "store"],
    "Bills": ["electricity", "water bill", "internet", "reliance jio", "bill"],
    "Rent": ["rent"],
    "Transfer": ["upi", "neft", "imps", "transfer", "to ", "from "],
    "Entertainment": ["netflix", "prime", "movie", "cinema"],
}

def categorize_description(desc: str):
    if not desc:
        return "Uncategorized"
    text = desc.lower()
    # check direct keywords
    for cat, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return cat
    # last resort: numbers -> Uncategorized
    return "Uncategorized"
