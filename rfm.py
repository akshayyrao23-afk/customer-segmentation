import pandas as pd

df = pd.read_excel("data/Online Retail.xlsx")
print(df.shape)

# clean the data
df = df.dropna(subset=["CustomerID"])
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
df = df.drop_duplicates()
df["Amount"] = df["Quantity"] * df["UnitPrice"]

# one row for each customer
today = df["InvoiceDate"].max() + pd.Timedelta(days=1)
rfm = df.groupby("CustomerID").agg(
    last_date=("InvoiceDate", "max"),
    frequency=("InvoiceNo", "nunique"),
    monetary=("Amount", "sum")
).reset_index()
rfm["recency"] = (today - rfm["last_date"]).dt.days

# give scores from 1 (low) to 4 (high)
rfm["R"] = pd.qcut(rfm["recency"].rank(method="first"), 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)

def segment(row):
    if row["R"] >= 3 and row["F"] >= 3 and row["M"] >= 3:
        return "Best customers"
    if row["R"] >= 3 and row["F"] <= 2:
        return "New or occasional"
    if row["R"] <= 2 and row["F"] >= 3:
        return "At risk"
    if row["R"] <= 2:
        return "Inactive"
    return "Regular"

rfm["segment"] = rfm.apply(segment, axis=1)

summary = rfm.groupby("segment").agg(
    customers=("CustomerID", "count"),
    revenue=("monetary", "sum")
).round(0)
print(summary)

rfm.to_csv("data/rfm.csv", index=False)
