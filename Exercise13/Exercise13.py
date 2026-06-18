# ==========================================================
# Exercise 13 : Website Traffic Analysis
# ==========================================================
# Objective:
# Analyze hourly website visitors data.
#
# Tasks:
# 1. Find Peak Traffic Hour
# 2. Find Least Busy Hour
# 3. Calculate Average Traffic
# 4. Predict Next Day Traffic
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


def website_traffic_analysis(visitors):

    # -----------------------------
    # Peak Traffic Hour
    # -----------------------------
    peak_visitors = max(visitors)
    peak_hour = visitors.index(peak_visitors) + 1

    # -----------------------------
    # Least Busy Hour
    # -----------------------------
    least_visitors = min(visitors)
    least_hour = visitors.index(least_visitors) + 1

    # -----------------------------
    # Average Traffic
    # -----------------------------
    average_traffic = round(
        sum(visitors) / len(visitors),
        2
    )

    # -----------------------------
    # Traffic Prediction
    # Simple Average Based Prediction
    # -----------------------------
    predicted_traffic = round(
        average_traffic * 24,
        2
    )

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_traffic = sorted(visitors)

    descending_traffic = sorted(
        visitors,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Peak Hour", peak_hour],
        ["Peak Visitors", peak_visitors],
        ["Least Busy Hour", least_hour],
        ["Least Visitors", least_visitors],
        ["Average Traffic", average_traffic],
        ["Predicted Next Day Traffic", predicted_traffic]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      WEBSITE TRAFFIC REPORT")
    print("=" * 60)

    print("Peak Traffic Hour :", peak_hour)
    print("Peak Visitors     :", peak_visitors)

    print("\nLeast Busy Hour :", least_hour)
    print("Least Visitors  :", least_visitors)

    print("\nAverage Traffic :", average_traffic)

    print(
        "Predicted Next Day Traffic :",
        predicted_traffic
    )

    print("\nAscending Traffic")
    print(ascending_traffic)

    print("\nDescending Traffic")
    print(descending_traffic)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise13_report.csv"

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
        range(1, len(visitors) + 1),
        visitors,
        marker="o"
    )

    plt.title("Hourly Website Traffic")

    plt.xlabel("Hour")

    plt.ylabel("Visitors")

    plt.grid(True)

    graph_file = "exercise13_graph.png"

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

    print("Total Hours      :", len(visitors))
    print("Peak Hour        :", peak_hour)
    print("Peak Visitors    :", peak_visitors)
    print("Average Traffic  :", average_traffic)
    print("Predicted Traffic:", predicted_traffic)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

hourly_visitors = [
    120, 150, 180, 200, 220, 250,
    300, 350, 400, 450, 500, 550,
    600, 580, 540, 500, 470, 430,
    390, 350, 300, 250, 200, 150
]

website_traffic_analysis(hourly_visitors)