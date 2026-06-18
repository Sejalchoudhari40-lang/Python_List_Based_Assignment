# ==========================================================
# Exercise 18 : Flight Delay Analysis
# ==========================================================
# Objective:
# Analyze daily flight delays and airline performance.
#
# Tasks:
# 1. Calculate Average Delay
# 2. Find Worst Delay
# 3. Count Delayed Flights
# 4. Generate Airline Performance Report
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


def flight_delay_analysis(delays):

    # -----------------------------
    # Average Delay
    # -----------------------------
    average_delay = round(
        sum(delays) / len(delays),
        2
    )

    # -----------------------------
    # Worst Delay
    # -----------------------------
    worst_delay = max(delays)

    # -----------------------------
    # Delayed Flights
    # -----------------------------
    delayed_flights = len(
        [delay for delay in delays if delay > 0]
    )

    on_time_flights = len(
        [delay for delay in delays if delay == 0]
    )

    # -----------------------------
    # Performance Rating
    # -----------------------------
    if average_delay <= 10:
        performance = "Excellent"

    elif average_delay <= 20:
        performance = "Good"

    elif average_delay <= 40:
        performance = "Average"

    else:
        performance = "Poor"

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_delays = sorted(delays)

    descending_delays = sorted(
        delays,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Average Delay", average_delay],
        ["Worst Delay", worst_delay],
        ["Delayed Flights", delayed_flights],
        ["On Time Flights", on_time_flights],
        ["Performance", performance]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      FLIGHT DELAY ANALYSIS REPORT")
    print("=" * 60)

    print("Average Delay :", average_delay, "minutes")
    print("Worst Delay   :", worst_delay, "minutes")

    print("\nDelayed Flights :", delayed_flights)
    print("On-Time Flights :", on_time_flights)

    print("\nPerformance Rating :", performance)

    print("\nAscending Delays")
    print(ascending_delays)

    print("\nDescending Delays")
    print(descending_delays)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise18_report.csv"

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
        delays,
        marker="o"
    )

    plt.title("Flight Delay Trend")

    plt.xlabel("Flight Number")

    plt.ylabel("Delay (Minutes)")

    plt.grid(True)

    graph_file = "exercise18_graph.png"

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

    print("Total Flights    :", len(delays))
    print("Average Delay    :", average_delay)
    print("Worst Delay      :", worst_delay)
    print("Delayed Flights  :", delayed_flights)
    print("Performance      :", performance)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

flight_delays = [
    5, 10, 0, 60, 15,
    20, 0, 5, 30, 45,
    10, 0, 25, 40, 5
]

flight_delay_analysis(flight_delays)