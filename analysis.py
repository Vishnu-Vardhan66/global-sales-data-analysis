# ============================================================
# Global Sales Data Analysis
# Author: Vishnu Vardhan Peram
# GitHub: github.com/Vishnu-Vardhan66
# Description: Analysing global superstore sales data to find
#              trends, top products, and regional performance
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── 1. CREATE SAMPLE DATASET ────────────────────────────────
print("=" * 55)
print("   GLOBAL SALES DATA ANALYSIS")
print("   Author: Vishnu Vardhan Peram")
print("=" * 55)
print("\n📦 Loading dataset...")

import random
random.seed(42)

categories    = ['Electronics', 'Furniture', 'Office Supplies', 'Clothing', 'Food & Beverage']
regions       = ['North', 'South', 'East', 'West', 'Central']
months        = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

rows = []
for i in range(500):
    cat    = random.choice(categories)
    region = random.choice(regions)
    month  = random.choice(months)
    sales  = round(random.uniform(100, 5000), 2)
    profit = round(sales * random.uniform(0.05, 0.40), 2)
    qty    = random.randint(1, 50)
    rows.append({'Category': cat, 'Region': region, 'Month': month,
                 'Sales': sales, 'Profit': profit, 'Quantity': qty})

df = pd.DataFrame(rows)
df.to_csv('sales_data.csv', index=False)
print(f"✅ Dataset created: {len(df)} records\n")

# ── 2. BASIC EXPLORATION ────────────────────────────────────
print("─" * 55)
print("📊 DATASET OVERVIEW")
print("─" * 55)
print(f"Shape        : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Columns      : {list(df.columns)}")
print(f"Missing values: {df.isnull().sum().sum()}")
print("\nFirst 5 rows:")
print(df.head().to_string(index=False))

# ── 3. SUMMARY STATISTICS ───────────────────────────────────
print("\n─" * 55)
print("📈 SUMMARY STATISTICS")
print("─" * 55)
print(df[['Sales','Profit','Quantity']].describe().round(2).to_string())

# ── 4. KEY INSIGHTS ─────────────────────────────────────────
print("\n─" * 55)
print("🔍 KEY BUSINESS INSIGHTS")
print("─" * 55)

total_sales  = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_margin   = (total_profit / total_sales) * 100

print(f"💰 Total Sales       : £{total_sales:,.2f}")
print(f"📈 Total Profit      : £{total_profit:,.2f}")
print(f"📊 Avg Profit Margin : {avg_margin:.1f}%")

print("\n🏆 Top Category by Sales:")
top_cat = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
for cat, val in top_cat.items():
    print(f"   {cat:<20} £{val:>10,.2f}")

print("\n🌍 Top Region by Profit:")
top_reg = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
for reg, val in top_reg.items():
    print(f"   {reg:<20} £{val:>10,.2f}")

# ── 5. VISUALISATIONS ───────────────────────────────────────
print("\n─" * 55)
print("🎨 Generating visualisations...")
print("─" * 55)

sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Global Sales Data Analysis\nby Vishnu Vardhan Peram',
             fontsize=15, fontweight='bold', y=1.01)

# Chart 1 — Sales by Category
cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
bars = axes[0,0].bar(cat_sales.index, cat_sales.values,
                     color=sns.color_palette("Blues_d", len(cat_sales)))
axes[0,0].set_title('Total Sales by Category', fontweight='bold')
axes[0,0].set_xlabel('Category')
axes[0,0].set_ylabel('Total Sales (£)')
axes[0,0].tick_params(axis='x', rotation=20)
for bar, val in zip(bars, cat_sales.values):
    axes[0,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                   f'£{val:,.0f}', ha='center', va='bottom', fontsize=8)

# Chart 2 — Profit by Region
reg_profit = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
axes[0,1].barh(reg_profit.index, reg_profit.values,
               color=sns.color_palette("Greens_d", len(reg_profit)))
axes[0,1].set_title('Total Profit by Region', fontweight='bold')
axes[0,1].set_xlabel('Total Profit (£)')
axes[0,1].set_ylabel('Region')

# Chart 3 — Sales vs Profit scatter
axes[1,0].scatter(df['Sales'], df['Profit'],
                  c=pd.factorize(df['Category'])[0],
                  cmap='tab10', alpha=0.6, edgecolors='white', linewidth=0.3)
axes[1,0].set_title('Sales vs Profit Correlation', fontweight='bold')
axes[1,0].set_xlabel('Sales (£)')
axes[1,0].set_ylabel('Profit (£)')

# Chart 4 — Sales distribution
axes[1,1].hist(df['Sales'], bins=25, color='steelblue', edgecolor='white', alpha=0.85)
axes[1,1].axvline(df['Sales'].mean(), color='red', linestyle='--',
                  linewidth=1.5, label=f"Mean: £{df['Sales'].mean():,.0f}")
axes[1,1].set_title('Sales Distribution', fontweight='bold')
axes[1,1].set_xlabel('Sales (£)')
axes[1,1].set_ylabel('Frequency')
axes[1,1].legend()

plt.tight_layout()
plt.savefig('sales_analysis.png', dpi=150, bbox_inches='tight')
print("✅ Chart saved as sales_analysis.png")

print("\n" + "=" * 55)
print("✅ ANALYSIS COMPLETE!")
print("=" * 55)
print("\nFiles generated:")
print("  📄 sales_data.csv       — raw dataset")
print("  📊 sales_analysis.png   — visualisation charts")
print("\nRun this project:")
print("  python analysis.py")
