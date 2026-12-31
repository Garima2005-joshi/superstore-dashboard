"""Usage: python build_data.py "sample_-_superstore.xls"  (needs pandas and xlrd)"""
import json, sys
import pandas as pd

d = pd.read_excel(sys.argv[1], sheet_name="Orders")
d["Year"] = d["Order Date"].dt.year.astype(str)
d["Month"] = d["Order Date"].dt.strftime("%Y-%m")
d["Order"] = pd.factorize(d["Order ID"])[0]
cols = ["Year", "Region", "Category", "Segment", "Month", "Sub-Category", "Sales", "Profit", "Order"]
with open("data.js", "w") as f:
    f.write("const ROWS = " + json.dumps(d[cols].round(2).values.tolist(), separators=(",", ":")) + ";\n")
