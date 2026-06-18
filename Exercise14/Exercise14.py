# ==========================================================
# Exercise 14 : Sensor Data Processing
# ==========================================================
# Objective:
# Process temperature sensor readings.
#
# Tasks:
# 1. Remove Outliers
# 2. Smooth Noisy Data
# 3. Calculate Moving Average
# 4. Generate Processed Dataset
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


def sensor_data_processing(sensor_data):

    # -----------------------------
    # Remove Outliers
    # Valid Range: 0°C to 50°C
    # -----------------------------
    cleaned_data = []

    for value in sensor_data:

        if 0 <= value <= 50:
            cleaned_data.append(value)

    # -----------------------------
    # Moving Average (Window = 3)
    # -----------------------------
    moving_average = []

    for i in range(len(cleaned_data) - 2):

        avg = round(
            sum(cleaned_data[i:i+3]) / 3,
            2
        )

        moving_average.append(avg)

    # -----------------------------
    # Smoothed Data
    # -----------------------------
    smoothed_data = moving_average

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_data = sorted(cleaned_data)

    descending_data = sorted(
        cleaned_data,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Original Readings", len(sensor_data)],
        ["Valid Readings", len(cleaned_data)],
        ["Removed Outliers",
         len(sensor_data) - len(cleaned_data)],
        ["Maximum Reading", max(cleaned_data)],
        ["Minimum Reading", min(cleaned_data)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      SENSOR DATA PROCESSING REPORT")
    print("=" * 60)

    print("Original Dataset")
    print(sensor_data)

    print("\nProcessed Dataset")
    print(cleaned_data)

    print("\nMoving Average")
    print(moving_average)

    print("\nAscending Data")
    print(ascending_data)

    print("\nDescending Data")
    print(descending_data)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise14_report.csv"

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
        cleaned_data,
        marker="o",
        label="Cleaned Data"
    )

    plt.title("Sensor Data Processing")

    plt.xlabel("Reading Number")

    plt.ylabel("Temperature")

    plt.grid(True)

    graph_file = "exercise14_graph.png"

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

    print("Total Readings   :", len(sensor_data))
    print("Valid Readings   :", len(cleaned_data))
    print(
        "Outliers Removed :",
        len(sensor_data) - len(cleaned_data)
    )

    print("Maximum Reading :", max(cleaned_data))
    print("Minimum Reading :", min(cleaned_data))

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

sensor_readings = [
    20, 21, 22, 23, 24,
    100, 25, 26, 27, 28,
    -5, 29, 30, 31, 32,
    80, 33, 34, 35
]

sensor_data_processing(sensor_readings)