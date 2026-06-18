# ==========================================================
# Exercise 6 : Temperature Trend Analysis
# ==========================================================
# Objective:
# Analyze yearly temperature data.
#
# Tasks:
# 1. Find Hottest Day
# 2. Find Coldest Day
# 3. Calculate Monthly Average Temperature
# 4. Detect Heatwave Periods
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


def temperature_trend_analysis(temperatures):

    # -----------------------------
    # Hottest & Coldest Day
    # -----------------------------
    hottest_temperature = max(temperatures)
    coldest_temperature = min(temperatures)

    hottest_day = temperatures.index(hottest_temperature) + 1
    coldest_day = temperatures.index(coldest_temperature) + 1

    # -----------------------------
    # Monthly Averages
    # -----------------------------
    monthly_averages = []

    for month in range(12):

        start = month * 30
        end = start + 30

        monthly_data = temperatures[start:end]

        monthly_avg = round(
            sum(monthly_data) / len(monthly_data),
            2
        )

        monthly_averages.append(monthly_avg)

    # -----------------------------
    # Heatwave Detection
    # Temperature >= 40
    # -----------------------------
    heatwave_days = []

    for day, temp in enumerate(temperatures):

        if temp >= 40:
            heatwave_days.append(day + 1)

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_temps = sorted(temperatures)

    descending_temps = sorted(
        temperatures,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Hottest Temperature", hottest_temperature],
        ["Hottest Day", hottest_day],
        ["Coldest Temperature", coldest_temperature],
        ["Coldest Day", coldest_day],
        ["Heatwave Days", len(heatwave_days)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      TEMPERATURE TREND REPORT")
    print("=" * 60)

    print("Hottest Temperature :", hottest_temperature)
    print("Hottest Day         :", hottest_day)

    print("Coldest Temperature :", coldest_temperature)
    print("Coldest Day         :", coldest_day)

    print("\nMonthly Averages")
    print(monthly_averages)

    print("\nHeatwave Days")
    print(heatwave_days)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise6_report.csv"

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
        temperatures,
        marker="."
    )

    plt.title("Yearly Temperature Trend")

    plt.xlabel("Day Number")

    plt.ylabel("Temperature (°C)")

    plt.grid(True)

    graph_file = "exercise6_graph.png"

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

    print("Total Days :", len(temperatures))
    print("Hottest Temperature :", hottest_temperature)
    print("Coldest Temperature :", coldest_temperature)
    print("Total Heatwave Days :", len(heatwave_days))

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

# 360 temperature readings (12 months × 30 days)

temperatures = []

for day in range(360):

    temp = 25 + (day % 20)

    temperatures.append(temp)

temperature_trend_analysis(temperatures)
