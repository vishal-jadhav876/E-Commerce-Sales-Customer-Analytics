from pathlib import Path
import warnings
import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore", category=FutureWarning)

# ============================================================
# E-Commerce Sales & Customer Analytics
# Dataset: Brazilian E-Commerce (Olist) CSV files
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "screenshots"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)


def load_csv(filename):
    """Load one CSV file and report its dimensions."""
    path = DATASET_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Could not find: {path}\n"
            "Check that the CSV file is inside the project's dataset folder."
        )
    df = pd.read_csv(path)
    print(f"Loaded {filename}: {df.shape[0]:,} rows x {df.shape[1]} columns")
    return df


def save_csv(df, filename):
    """Save analysis output as CSV."""
    path = OUTPUT_DIR / filename
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"Saved: {path}")


def save_bar_chart(series, title, xlabel, ylabel, filename, horizontal=False):
    """Create and save a chart if data is available."""
    if series is None or series.empty:
        print(f"Skipped chart (no data): {title}")
        return

    plt.figure(figsize=(12, 6))
    if horizontal:
        series.sort_values().plot(kind="barh")
    else:
        series.plot(kind="bar")

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    path = CHART_DIR / filename
    plt.savefig(path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"Saved chart: {path}")


def main():
    print("\n" + "=" * 65)
    print("E-COMMERCE SALES & CUSTOMER ANALYTICS")
    print("=" * 65)

    # 1. Load all nine datasets
    customers = load_csv("olist_customers_dataset.csv")
    geolocation = load_csv("olist_geolocation_dataset.csv")
    orders = load_csv("olist_orders_dataset.csv")
    order_items = load_csv("olist_order_items_dataset.csv")
    payments = load_csv("olist_order_payments_dataset.csv")
    reviews = load_csv("olist_order_reviews_dataset.csv")
    products = load_csv("olist_products_dataset.csv")
    sellers = load_csv("olist_sellers_dataset.csv")
    category_translation = load_csv("product_category_name_translation.csv")

    # 2. Data quality report
    print("\n" + "-" * 65)
    print("2. DATA QUALITY CHECK")
    print("-" * 65)

    datasets = {
        "customers": customers,
        "geolocation": geolocation,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "reviews": reviews,
        "products": products,
        "sellers": sellers,
        "category_translation": category_translation,
    }

    quality_rows = []
    for name, df in datasets.items():
        quality_rows.append({
            "dataset": name,
            "rows": len(df),
            "columns": len(df.columns),
            "duplicate_rows": int(df.duplicated().sum()),
            "missing_cells": int(df.isna().sum().sum()),
        })
    quality_report = pd.DataFrame(quality_rows)
    print(quality_report.to_string(index=False))
    save_csv(quality_report, "data_quality_report.csv")

    # Make analysis-safe copies and parse date columns.
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"], errors="coerce"
    )
    for col in [
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]:
        if col in orders.columns:
            orders[col] = pd.to_datetime(orders[col], errors="coerce")

    for col in ["price", "freight_value"]:
        if col in order_items.columns:
            order_items[col] = pd.to_numeric(order_items[col], errors="coerce")

    payments["payment_value"] = pd.to_numeric(
        payments["payment_value"], errors="coerce"
    )
    payments["payment_installments"] = pd.to_numeric(
        payments["payment_installments"], errors="coerce"
    )
    reviews["review_score"] = pd.to_numeric(reviews["review_score"], errors="coerce")

    # 3. Overall KPI summary
    print("\n" + "-" * 65)
    print("3. OVERALL BUSINESS KPIs")
    print("-" * 65)

    total_orders = int(orders["order_id"].nunique())
    delivered_orders = int((orders["order_status"] == "delivered").sum())
    total_customers = int(customers["customer_unique_id"].nunique())
    total_items_revenue = float(order_items["price"].sum(skipna=True))
    total_payment_value = float(payments["payment_value"].sum(skipna=True))
    average_order_value = (
        total_payment_value / total_orders if total_orders else 0.0
    )
    delivery_rate = delivered_orders / total_orders * 100 if total_orders else 0.0

    kpis = pd.DataFrame([
        {"metric": "Total Orders", "value": total_orders},
        {"metric": "Delivered Orders", "value": delivered_orders},
        {"metric": "Unique Customers", "value": total_customers},
        {"metric": "Item Revenue (price only, R$)", "value": round(total_items_revenue, 2)},
        {"metric": "Total Payment Value (R$)", "value": round(total_payment_value, 2)},
        {"metric": "Average Payment Value per Order (R$)", "value": round(average_order_value, 2)},
        {"metric": "Delivered Order Rate (%)", "value": round(delivery_rate, 2)},
    ])
    print(kpis.to_string(index=False))
    save_csv(kpis, "overall_kpis.csv")

    # 4. Monthly sales: aggregate payments by order purchase month.
    print("\n" + "-" * 65)
    print("4. MONTHLY SALES ANALYSIS")
    print("-" * 65)

    order_payments = orders[["order_id", "order_purchase_timestamp"]].merge(
        payments[["order_id", "payment_value"]], on="order_id", how="left"
    )
    order_payments = order_payments.dropna(subset=["order_purchase_timestamp"])
    order_payments["month"] = (
        order_payments["order_purchase_timestamp"].dt.to_period("M").astype(str)
    )
    monthly_sales = (
        order_payments.groupby("month", as_index=False)["payment_value"]
        .sum()
        .rename(columns={"payment_value": "total_payment_value"})
        .sort_values("month")
    )
    print(monthly_sales.tail(12).to_string(index=False))
    save_csv(monthly_sales, "monthly_sales.csv")

    if not monthly_sales.empty:
        plt.figure(figsize=(13, 6))
        plt.plot(
            monthly_sales["month"],
            monthly_sales["total_payment_value"],
            marker="o",
            linewidth=1.8,
        )
        plt.title("Monthly E-Commerce Payment Value")
        plt.xlabel("Purchase Month")
        plt.ylabel("Payment Value (R$)")
        plt.xticks(rotation=60, ha="right")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        chart_path = CHART_DIR / "monthly_sales.png"
        plt.savefig(chart_path, dpi=200, bbox_inches="tight")
        plt.close()
        print(f"Saved chart: {chart_path}")

    # 5. Product category analysis
    print("\n" + "-" * 65)
    print("5. TOP PRODUCT CATEGORIES")
    print("-" * 65)

    category_data = order_items.merge(
        products[["product_id", "product_category_name"]],
        on="product_id",
        how="left",
    )
    category_data = category_data.merge(
        category_translation,
        on="product_category_name",
        how="left",
    )
    category_data["category_name"] = category_data[
        "product_category_name_english"
    ].fillna(category_data["product_category_name"])
    category_data["category_name"] = category_data["category_name"].fillna(
        "unknown"
    )

    category_sales = (
        category_data.groupby("category_name", as_index=False)
        .agg(
            item_revenue=("price", "sum"),
            items_sold=("order_item_id", "count"),
            unique_products=("product_id", "nunique"),
        )
        .sort_values("item_revenue", ascending=False)
    )
    save_csv(category_sales, "category_analysis.csv")
    top_categories = category_sales.head(10)
    print(top_categories.to_string(index=False))
    save_bar_chart(
        top_categories.set_index("category_name")["item_revenue"],
        "Top 10 Product Categories by Item Revenue",
        "Revenue (R$)",
        "Product Category",
        "top_10_categories.png",
        horizontal=True,
    )

    # 6. Customer city and customer spending analysis
    print("\n" + "-" * 65)
    print("6. CUSTOMER ANALYSIS")
    print("-" * 65)

    city_analysis = (
        customers.groupby(["customer_city", "customer_state"], dropna=False)
        ["customer_unique_id"]
        .nunique()
        .reset_index(name="unique_customers")
        .sort_values("unique_customers", ascending=False)
    )
    save_csv(city_analysis, "customer_city_analysis.csv")
    print("Top 10 customer cities:")
    print(city_analysis.head(10).to_string(index=False))
    save_bar_chart(
        city_analysis.head(10).set_index("customer_city")["unique_customers"],
        "Top 10 Cities by Unique Customers",
        "Unique Customers",
        "City",
        "top_10_customer_cities.png",
        horizontal=True,
    )

    customer_orders = orders[["order_id", "customer_id", "order_purchase_timestamp"]].merge(
        customers[["customer_id", "customer_unique_id", "customer_city", "customer_state"]],
        on="customer_id",
        how="left",
    )
    payment_by_order = payments.groupby("order_id", as_index=False)["payment_value"].sum()
    customer_orders = customer_orders.merge(payment_by_order, on="order_id", how="left")
    customer_spending = (
        customer_orders.groupby(
            ["customer_unique_id", "customer_city", "customer_state"], dropna=False
        )
        .agg(
            orders=("order_id", "nunique"),
            total_payment_value=("payment_value", "sum"),
        )
        .reset_index()
        .sort_values("total_payment_value", ascending=False)
    )
    save_csv(customer_spending, "customer_spending_analysis.csv")
    print("\nTop 10 customers by total payment value:")
    print(customer_spending.head(10).to_string(index=False))

    # 7. Payment method analysis
    print("\n" + "-" * 65)
    print("7. PAYMENT METHOD ANALYSIS")
    print("-" * 65)

    payment_analysis = (
        payments.groupby("payment_type", dropna=False)
        .agg(
            payment_records=("order_id", "size"),
            unique_orders=("order_id", "nunique"),
            total_payment_value=("payment_value", "sum"),
            average_payment_value=("payment_value", "mean"),
        )
        .reset_index()
        .sort_values("total_payment_value", ascending=False)
    )
    save_csv(payment_analysis, "payment_analysis.csv")
    print(payment_analysis.to_string(index=False))
    save_bar_chart(
        payment_analysis.set_index("payment_type")["total_payment_value"],
        "Payment Value by Payment Method",
        "Payment Method",
        "Payment Value (R$)",
        "payment_method_analysis.png",
    )

    # 8. Order status and delivery performance
    print("\n" + "-" * 65)
    print("8. ORDER STATUS & DELIVERY PERFORMANCE")
    print("-" * 65)

    order_status = (
        orders["order_status"].value_counts(dropna=False)
        .rename_axis("order_status")
        .reset_index(name="orders")
    )
    save_csv(order_status, "order_status_analysis.csv")
    print(order_status.to_string(index=False))
    save_bar_chart(
        order_status.set_index("order_status")["orders"],
        "Orders by Status",
        "Order Status",
        "Number of Orders",
        "order_status_analysis.png",
    )

    delivery = orders.dropna(
        subset=["order_delivered_customer_date", "order_purchase_timestamp"]
    ).copy()
    delivery["delivery_days"] = (
        delivery["order_delivered_customer_date"]
        - delivery["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400
    delivery = delivery[delivery["delivery_days"] >= 0]
    delivery["delivery_delay_days"] = (
        delivery["order_delivered_customer_date"]
        - delivery["order_estimated_delivery_date"]
    ).dt.total_seconds() / 86400

    delivery_summary = pd.DataFrame([{
        "orders_with_delivery_dates": int(len(delivery)),
        "average_delivery_days": round(float(delivery["delivery_days"].mean()), 2) if len(delivery) else None,
        "median_delivery_days": round(float(delivery["delivery_days"].median()), 2) if len(delivery) else None,
        "delivered_after_estimate": int((delivery["delivery_delay_days"] > 0).sum()) if len(delivery) else 0,
        "delivered_on_or_before_estimate": int((delivery["delivery_delay_days"] <= 0).sum()) if len(delivery) else 0,
    }])
    print(delivery_summary.to_string(index=False))
    save_csv(delivery_summary, "delivery_performance.csv")

    # 9. Review analysis
    print("\n" + "-" * 65)
    print("9. CUSTOMER REVIEW ANALYSIS")
    print("-" * 65)

    review_summary = (
        reviews["review_score"].value_counts(dropna=False)
        .sort_index()
        .rename_axis("review_score")
        .reset_index(name="review_count")
    )
    save_csv(review_summary, "review_score_distribution.csv")
    print(review_summary.to_string(index=False))
    average_review = reviews["review_score"].mean()
    print(f"Average review score: {average_review:.2f}" if pd.notna(average_review) else "Average review score: N/A")
    save_bar_chart(
        reviews["review_score"].dropna().value_counts().sort_index(),
        "Customer Review Score Distribution",
        "Review Score",
        "Number of Reviews",
        "review_score_distribution.png",
    )

    # 10. Seller analysis
    print("\n" + "-" * 65)
    print("10. SELLER ANALYSIS")
    print("-" * 65)

    seller_analysis = (
        order_items.groupby("seller_id", as_index=False)
        .agg(
            items_sold=("order_item_id", "count"),
            item_revenue=("price", "sum"),
            average_item_price=("price", "mean"),
        )
        .merge(sellers, on="seller_id", how="left")
        .sort_values("item_revenue", ascending=False)
    )
    save_csv(seller_analysis, "seller_analysis.csv")
    print("Top 10 sellers by item revenue:")
    print(seller_analysis.head(10).to_string(index=False))

    # 11. Final completion summary
    print("\n" + "=" * 65)
    print("ANALYSIS COMPLETED SUCCESSFULLY")
    print("=" * 65)
    print(f"CSV results folder : {OUTPUT_DIR}")
    print(f"Charts folder      : {CHART_DIR}")
    print("Generated outputs include KPIs, monthly sales, categories,")
    print("customer analysis, payment methods, order status, delivery,")
    print("reviews, sellers, and data-quality reports.")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as exc:
        print("\nFILE ERROR:")
        print(exc)
    except KeyError as exc:
        print("\nCOLUMN ERROR:")
        print(f"A required column was not found: {exc}")
        print("Check that the CSV files match the Olist dataset and have not been renamed.")
    except Exception as exc:
        print("\nANALYSIS ERROR:")
        print(f"{type(exc).__name__}: {exc}")
        print("Check the error above. Your original CSV files are not modified.")
