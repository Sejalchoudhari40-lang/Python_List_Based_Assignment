# ==========================================================
# Exercise 7 : Stock Market Analyzer
# ==========================================================
# Objective:
# Analyze stock prices for one year.
#
# Tasks:
# 1. Find Highest Price
# 2. Find Lowest Price
# 3. Calculate Daily Returns
# 4. Find Longest Upward Trend
# 5. Find Longest Downward Trend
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


def stock_market_analyzer(prices):

    # -----------------------------
    # Highest & Lowest Price
    # -----------------------------
    highest_price = max(prices)
    lowest_price = min(prices)

    # -----------------------------
    # Daily Returns
    # -----------------------------
    daily_returns = []

    for i in range(1, len(prices)):

        daily_return = round(
            ((prices[i] - prices[i - 1]) /
             prices[i - 1]) * 100,
            2
        )

        daily_returns.append(daily_return)

    # -----------------------------
    # Longest Upward Trend
    # -----------------------------
    longest_upward = 0
    current_upward = 0

    for i in range(1, len(prices)):

        if prices[i] > prices[i - 1]:
            current_upward += 1
            longest_upward = max(
                longest_upward,
                current_upward
            )
        else:
            current_upward = 0

    # -----------------------------
    # Longest Downward Trend
    # -----------------------------
    longest_downward = 0
    current_downward = 0

    for i in range(1, len(prices)):

        if prices[i] < prices[i - 1]:
            current_downward += 1
            longest_downward = max(
                longest_downward,
                current_downward
            )
        else:
            current_downward = 0

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_prices = sorted(prices)

    descending_prices = sorted(
        prices,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Highest Price", highest_price],
        ["Lowest Price", lowest_price],
        ["Longest Upward Trend", longest_upward],
        ["Longest Downward Trend", longest_downward]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("         STOCK MARKET REPORT")
    print("=" * 60)

    print("Highest Price :", highest_price)
    print("Lowest Price  :", lowest_price)

    print("\nDaily Returns (%)")
    print(daily_returns[:10])

    print("\nLongest Upward Trend :", longest_upward)
    print("Longest Downward Trend :", longest_downward)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise7_report.csv"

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
        prices,
        marker="."
    )

    plt.title("Stock Price Trend")

    plt.xlabel("Day Number")

    plt.ylabel("Stock Price")

    plt.grid(True)

    graph_file = "exercise7_graph.png"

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

    print("Total Days :", len(prices))
    print("Highest Price :", highest_price)
    print("Lowest Price :", lowest_price)
    print("Longest Upward Trend :", longest_upward)
    print("Longest Downward Trend :", longest_downward)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

stock_prices = []

for day in range(365):

    price = 100 + (day % 30)

    stock_prices.append(price)

stock_market_analyzer(stock_prices)