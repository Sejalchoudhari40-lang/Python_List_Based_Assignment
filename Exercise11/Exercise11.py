# ==========================================================
# Exercise 11 : Fraud Detection Dataset
# ==========================================================
# Objective:
# Analyze transaction data and identify fraud candidates.
#
# Tasks:
# 1. Detect Transactions Above ₹50,000
# 2. Find Suspicious Patterns
# 3. Count Fraud Candidates
# 4. Calculate Fraud Percentage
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


def fraud_detection_analysis(transactions):

    # -----------------------------
    # Fraud Detection
    # -----------------------------
    fraud_transactions = []

    for amount in transactions:

        if amount > 50000:
            fraud_transactions.append(amount)

    fraud_count = len(fraud_transactions)

    fraud_percentage = round(
        (fraud_count / len(transactions)) * 100,
        2
    )

    # -----------------------------
    # Suspicious Transactions
    # Above ₹75,000
    # -----------------------------
    suspicious_transactions = []

    for amount in transactions:

        if amount > 75000:
            suspicious_transactions.append(amount)

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_transactions = sorted(transactions)

    descending_transactions = sorted(
        transactions,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Total Transactions", len(transactions)],
        ["Fraud Candidates", fraud_count],
        ["Fraud Percentage", fraud_percentage],
        ["Highest Transaction", max(transactions)],
        ["Lowest Transaction", min(transactions)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("        FRAUD DETECTION REPORT")
    print("=" * 60)

    print("Total Transactions :", len(transactions))

    print("\nFraud Transactions (>50000)")
    print(fraud_transactions)

    print("\nSuspicious Transactions (>75000)")
    print(suspicious_transactions)

    print("\nFraud Count :", fraud_count)

    print("Fraud Percentage :", fraud_percentage, "%")

    print("\nAscending Order")
    print(ascending_transactions)

    print("\nDescending Order")
    print(descending_transactions)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise11_report.csv"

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
    plt.figure(figsize=(10, 5))

    plt.plot(
        transactions,
        marker="o"
    )

    plt.title("Transaction Analysis")

    plt.xlabel("Transaction Number")

    plt.ylabel("Amount (₹)")

    plt.grid(True)

    graph_file = "exercise11_graph.png"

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

    print("Total Transactions :", len(transactions))
    print("Fraud Candidates   :", fraud_count)
    print("Fraud Percentage   :", fraud_percentage, "%")
    print("Highest Amount     :", max(transactions))
    print("Lowest Amount      :", min(transactions))

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

transactions = [
    5000,
    12000,
    60000,
    80000,
    15000,
    45000,
    90000,
    3000,
    75000,
    100000,
    22000,
    55000
]

fraud_detection_analysis(transactions)