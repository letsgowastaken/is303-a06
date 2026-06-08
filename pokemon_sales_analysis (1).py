'''
Jacob
IS 303 - A06

Pokemon ETB Sales Analysis
Looks at sales data from a card shop selling Pokemon ETBs and figures out
which ones make the most money and how sales trend over time.

Inputs:
- pokemon_sales.csv: 60 rows, columns: date, product, category, price, quantity

Processes:
- load_data(): reads the CSV into a DataFrame
- clean_data(): drops rows w missing prices, fixes the product names (title case, no extra spaces),
  converts date to datetime, adds a revenue column
- validate_data(): asserts no missing prices, all prices positive, dataframe isnt empty
- analyze_data(): groupby product for total revenue, groupby category for revenue,
  groupby week for sales trend
- create_chart(): bar chart of revenue by product saved as a png

Outputs:
- prints revenue per product
- prints revenue per category
- prints weekly sales trend
- saves bar chart as revenue_by_product.png
'''

import pandas as pd
import matplotlib.pyplot as plt


def load_data(filepath):
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows from {filepath}")
    return df


def clean_data(df):
    # drop the rows that dont have a price
    df = df.dropna(subset=["price"])

    # make sure price is a number bc empty strings can mess it up
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    # clean up the product names. some are lowercase or have extra spaces
    df["product"] = df["product"].str.strip().str.title()

    # convert the date column to actual dates
    df["date"] = pd.to_datetime(df["date"])

    # make a revenue column so we dont have to multiply every time
    df["revenue"] = df["price"] * df["quantity"]

    print(f"After cleaning: {len(df)} rows")
    return df


def validate_data(df):
    # double check the cleaning actually worked
    assert df["price"].notna().all(), "still have missing prices"
    assert (df["price"] > 0).all(), "prices should all be positive"
    assert len(df) > 0, "dataframe is empty after cleaning"
    print("All validation checks passed")


def analyze_data(df):
    # revenue per product
    product_revenue = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    print("")
    print("=== Revenue by Product ===")
    print(product_revenue)

    # revenue per category
    category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    print("")
    print("=== Revenue by Category ===")
    print(category_revenue)

    # weekly sales to see how things trended
    df["week"] = df["date"].dt.to_period("W")
    weekly = df.groupby("week")["revenue"].sum()
    print("")
    print("=== Weekly Revenue ===")
    print(weekly)

    return product_revenue


def create_chart(product_revenue):
    # bar chart of revenue per product
    product_revenue.plot(kind="bar", color="firebrick")
    plt.title("Pokemon ETB Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Revenue ($)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("revenue_by_product.png")
    plt.show()
    print("")
    print("Chart saved as revenue_by_product.png")


df = load_data("pokemon_sales.csv")
df = clean_data(df)
validate_data(df)
top_products = analyze_data(df)
create_chart(top_products)
