import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("retail_sales_dataset.csv")

print("=== 1. SHAPE & DATA QUALITY ===")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

math_mismatch = df[df["Total Amount"] != df["Quantity"] * df["Price per Unit"]]
print("Total Amount math mismatches:", len(math_mismatch))

print("\n=== 2. OVERALL SALES SUMMARY ===")
print(f"Total Sales: ${df['Total Amount'].sum():,.0f}")
print(f"Average Order Value: ${df['Total Amount'].mean():,.2f}")
print(f"Median Order Value: ${df['Total Amount'].median():,.2f}")

print("\n=== 3. SALES BY PRODUCT CATEGORY ===")
cat_summary = df.groupby("Product Category").agg(
    Orders=("Transaction ID", "count"),
    Total_Units=("Quantity", "sum"),
    Total_Sales=("Total Amount", "sum"),
    Avg_Order=("Total Amount", "mean")
).sort_values("Total_Sales", ascending=False)
print(cat_summary)

print("\n=== 4. MONTHLY SALES TREND ===")
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M")
monthly_sales = df.groupby("Month")["Total Amount"].sum()
print(monthly_sales)

print("\n=== 5. SALES BY GENDER ===")
print(df.groupby("Gender")["Total Amount"].agg(["count", "sum", "mean"]))

# Save visual chart
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

cat_sorted = cat_summary["Total_Sales"].sort_values()
bars = axes[0].barh(cat_sorted.index, cat_sorted.values, color=["#90cdf4", "#63b3ed", "#2b6cb0"])
axes[0].set_title("Total Sales by Product Category")
axes[0].set_xlabel("Total Sales ($)")
axes[0].set_xlim(0, cat_sorted.max() * 1.18)
for bar in bars:
    w = bar.get_width()
    axes[0].text(w + 5000, bar.get_y() + bar.get_height() / 2, f"${w:,.0f}", va="center", fontsize=9, fontweight="bold")

x_labels = [str(m) for m in monthly_sales.index]
axes[1].plot(x_labels, monthly_sales.values, marker="o", color="#2b6cb0", linewidth=2)
axes[1].set_title("Monthly Total Sales Trend")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Total Sales ($)")
axes[1].tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig("sales_eda_overview.png", dpi=200)
print("\nSaved sales_eda_overview.png!")