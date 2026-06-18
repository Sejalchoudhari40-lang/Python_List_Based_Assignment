# ==========================================================
# Exercise 3 : AI Dataset Cleaning
# ==========================================================
# Objective:
# Clean a dataset by removing invalid values and
# replacing missing values with mean.
#
# Tasks:
# 1. Remove Invalid Values
# 2. Replace Missing Values with Mean
# 3. Count Invalid Records
# 4. Generate Clean Dataset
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


def clean_dataset(data):

    # -----------------------------
    # Find Valid Values
    # -----------------------------
    valid_values = []

    invalid_count = 0

    for item in data:

        if isinstance(item, (int, float)) and item >= 0:
            valid_values.append(item)

        else:
            invalid_count += 1

    # -----------------------------
    # Calculate Mean
    # -----------------------------
    mean_value = sum(valid_values) / len(valid_values)

    # -----------------------------
    # Generate Clean Dataset
    # -----------------------------
    cleaned_data = []

    for item in data:

        if isinstance(item, (int, float)) and item >= 0:
            cleaned_data.append(item)

        else:
            cleaned_data.append(round(mean_value, 2))

    # -----------------------------
    # Sorted Data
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
        ["Valid Records", len(valid_values)],
        ["Invalid Records", invalid_count],
        ["Mean Value", round(mean_value, 2)],
        ["Clean Dataset Size", len(cleaned_data)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 50)
    print("          AI DATASET CLEANING REPORT")
    print("=" * 50)

    print("Original Dataset")
    print(data)

    print("\nCleaned Dataset")
    print(cleaned_data)

    print("\nInvalid Records :", invalid_count)

    print("Mean Value :", round(mean_value, 2))

    print("\nAscending Order")
    print(ascending_data)

    print("\nDescending Order")
    print(descending_data)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise3_report.csv"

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

    plt.plot(
        cleaned_data,
        marker="o"
    )

    plt.title("Clean Dataset Analysis")
    plt.xlabel("Record Number")
    plt.ylabel("Value")

    graph_file = "exercise3_graph.png"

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

    print("Total Records   :", len(data))
    print("Valid Records   :", len(valid_values))
    print("Invalid Records :", invalid_count)
    print("Mean Value      :", round(mean_value, 2))

    print("=" * 50)


# ==========================================================
# Main Program
# ==========================================================

dataset = [
    10,
    20,
    None,
    50,
    '',
    90,
    -5,
    'NA',
    100
]

clean_dataset(dataset)