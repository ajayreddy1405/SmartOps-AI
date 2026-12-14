
import pandas as pd


def analyze_sales(file_path):

    df = pd.read_csv(file_path)

    total_revenue = df["Sales"].sum()

    highest_product = (
        df.groupby("Product")["Sales"]
        .sum()
        .idxmax()
    )

    lowest_month = (
        df.groupby("Month")["Sales"]
        .sum()
        .idxmin()
    )

    average_sales = df["Sales"].mean()

    return {
        "total_revenue": int(total_revenue),
        "highest_revenue_product": highest_product,
        "lowest_sales_month": lowest_month,
        "average_sales": round(float(average_sales), 2)
    }
