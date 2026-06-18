# ==========================================================
# Exercise 9 : Sales Data Analysis
# ==========================================================
# Objective:
# Analyze sales data of 10 branches.
#
# Tasks:
# 1. Find Best Performing Branch
# 2. Find Worst Performing Branch
# 3. Calculate Annual Sales
# 4. Generate Ranking List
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


def sales_data_analysis(branch_sales):

    # -----------------------------
    # Best & Worst Branch
    # -----------------------------
    best_sales = max(branch_sales)
    worst_sales = min(branch_sales)

    best_branch = branch_sales.index(best_sales) + 1
    worst_branch = branch_sales.index(worst_sales) + 1

    # -----------------------------
    # Annual Sales
    # -----------------------------
    annual_sales = sum(branch_sales)

    # -----------------------------
    # Ranking
    # -----------------------------
    ranking = sorted(
        enumerate(branch_sales, start=1),
        key=lambda x: x[1],
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Best Branch", best_branch],
        ["Best Sales", best_sales],
        ["Worst Branch", worst_branch],
        ["Worst Sales", worst_sales],
        ["Annual Sales", annual_sales]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("          SALES DATA REPORT")
    print("=" * 60)

    print("Best Branch :", best_branch)
    print("Best Sales  :", best_sales)

    print("\nWorst Branch :", worst_branch)
    print("Worst Sales  :", worst_sales)

    print("\nAnnual Sales :", annual_sales)

    print("\nBranch Ranking")

    for rank, (branch, sales) in enumerate(ranking, start=1):
        print(
            f"Rank {rank} -> Branch {branch} : {sales}"
        )

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise9_report.csv"

    with open(csv_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        for row in results:
            writer.writerow(row)

    print("\nCSV File Created Successfully")
    print(csv_file)

    # -----------------------------
    # Graph Generation
    # -----------------------------
    plt.figure(figsize=(8, 5))

    plt.bar(
        range(1, len(branch_sales) + 1),
        branch_sales
    )

    plt.title("Branch Sales Analysis")

    plt.xlabel("Branch Number")

    plt.ylabel("Sales")

    graph_file = "exercise9_graph.png"

    plt.savefig(graph_file)

    plt.close()

    print("Graph Saved Successfully")
    print(graph_file)

    # -----------------------------
    # Summary Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("SUMMARY REPORT")
    print("=" * 60)

    print("Total Branches :", len(branch_sales))
    print("Best Branch    :", best_branch)
    print("Worst Branch   :", worst_branch)
    print("Annual Sales   :", annual_sales)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

branch_sales = [
    50000,
    70000,
    65000,
    80000,
    55000,
    72000,
    68000,
    75000,
    62000,
    90000
]

sales_data_analysis(branch_sales)