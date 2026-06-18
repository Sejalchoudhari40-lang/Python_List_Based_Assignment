# ==========================================================
# Exercise 2 : Customer Spending Analysis
# ==========================================================
# Objective:
# Analyze customer monthly spending data.
#
# Tasks:
# 1. Find Top 5 Spenders
# 2. Find Bottom 5 Spenders
# 3. Calculate Median Spending
# 4. Calculate Total Revenue
# 5. Identify Customers Contributing 80% Revenue
#
# Bonus:
# - Nested Lists
# - Sorting
# - CSV Export
# - Matplotlib Visualization
# - Summary Report
# ==========================================================

import csv
import matplotlib.pyplot as plt


def customer_spending_analysis(spending):

    # -----------------------------
    # Sorting
    # -----------------------------
    sorted_spending = sorted(spending)

    top_5_spenders = sorted(spending, reverse=True)[:5]
    bottom_5_spenders = sorted_spending[:5]

    # -----------------------------
    # Median
    # -----------------------------
    n = len(sorted_spending)

    if n % 2 == 0:
        median_spending = (
            sorted_spending[n//2 - 1]
            + sorted_spending[n//2]
        ) / 2
    else:
        median_spending = sorted_spending[n//2]

    # -----------------------------
    # Revenue
    # -----------------------------
    total_revenue = sum(spending)

    # -----------------------------
    # 80% Revenue Customers
    # -----------------------------
    revenue_target = total_revenue * 0.80

    sorted_desc = sorted(
        spending,
        reverse=True
    )

    cumulative = 0
    important_customers = []

    for amount in sorted_desc:
        cumulative += amount
        important_customers.append(amount)

        if cumulative >= revenue_target:
            break

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Total Revenue", total_revenue],
        ["Median Spending", median_spending],
        ["Top Customer Spending", top_5_spenders[0]],
        ["80 Percent Revenue Target", revenue_target]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 50)
    print("      CUSTOMER SPENDING REPORT")
    print("=" * 50)

    print(f"Total Revenue       : {total_revenue}")
    print(f"Median Spending     : {median_spending}")

    print("\nTop 5 Spenders")
    print(top_5_spenders)

    print("\nBottom 5 Spenders")
    print(bottom_5_spenders)

    print("\nCustomers Contributing 80% Revenue")
    print(important_customers)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise2_report.csv"

    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        for row in results:
            writer.writerow(row)

    print("\nCSV File Created Successfully")
    print(csv_file)

    # -----------------------------
    # Graph
    # -----------------------------
    plt.figure(figsize=(8, 5))

    plt.bar(
        range(1, len(spending) + 1),
        spending
    )

    plt.title("Customer Spending Analysis")
    plt.xlabel("Customer Number")
    plt.ylabel("Spending Amount")

    graph_file = "exercise2_graph.png"

    plt.savefig(graph_file)
    plt.close()

    print("Graph Saved Successfully")
    print(graph_file)

    # -----------------------------
    # Summary Report
    # -----------------------------
    print("\n")
    print("=" * 50)
    print("SUMMARY REPORT")
    print("=" * 50)

    print("Total Customers :", len(spending))
    print("Total Revenue   :", total_revenue)
    print("Median Spending :", median_spending)
    print("Highest Spending:", max(spending))
    print("Lowest Spending :", min(spending))

    print("=" * 50)


# ==========================================================
# Main Program
# ==========================================================

customer_spending = [
    5000,
    12000,
    8000,
    20000,
    15000,
    3000,
    25000,
    7000,
    10000,
    18000
]

customer_spending_analysis(customer_spending)