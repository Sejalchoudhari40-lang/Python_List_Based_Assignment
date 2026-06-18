# ==========================================================
# Exercise 5 : Hospital Patient Monitoring
# ==========================================================
# Objective:
# Analyze oxygen levels of hospital patients.
#
# Tasks:
# 1. Count Critical Patients (<90)
# 2. Count Safe Patients (>95)
# 3. Calculate Average Oxygen Level
# 4. Generate Patient Risk Report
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


def hospital_patient_monitoring(oxygen_levels):

    # -----------------------------
    # Critical Patients
    # -----------------------------
    critical_patients = len(
        [level for level in oxygen_levels if level < 90]
    )

    # -----------------------------
    # Safe Patients
    # -----------------------------
    safe_patients = len(
        [level for level in oxygen_levels if level > 95]
    )

    # -----------------------------
    # Average Oxygen Level
    # -----------------------------
    average_oxygen = (
        sum(oxygen_levels) / len(oxygen_levels)
    )

    # -----------------------------
    # Risk Classification
    # -----------------------------
    risk_report = []

    for level in oxygen_levels:

        if level < 90:
            status = "Critical"

        elif level <= 95:
            status = "Moderate"

        else:
            status = "Safe"

        risk_report.append([level, status])

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_levels = sorted(oxygen_levels)

    descending_levels = sorted(
        oxygen_levels,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Total Patients", len(oxygen_levels)],
        ["Critical Patients", critical_patients],
        ["Safe Patients", safe_patients],
        ["Average Oxygen", round(average_oxygen, 2)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 55)
    print("      HOSPITAL PATIENT REPORT")
    print("=" * 55)

    print("Total Patients    :", len(oxygen_levels))
    print("Critical Patients :", critical_patients)
    print("Safe Patients     :", safe_patients)
    print("Average Oxygen    :", round(average_oxygen, 2))

    print("\nPatient Risk Report")

    for patient in risk_report:
        print(patient)

    print("\nAscending Order")
    print(ascending_levels)

    print("\nDescending Order")
    print(descending_levels)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise5_report.csv"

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

    plt.plot(
        oxygen_levels,
        marker="o"
    )

    plt.title("Patient Oxygen Levels")

    plt.xlabel("Patient Number")

    plt.ylabel("Oxygen Level (%)")

    plt.grid(True)

    graph_file = "exercise5_graph.png"

    plt.savefig(graph_file)

    plt.close()

    print("Graph Saved Successfully")
    print(graph_file)

    # -----------------------------
    # Summary Report
    # -----------------------------
    print("\n")
    print("=" * 55)
    print("SUMMARY REPORT")
    print("=" * 55)

    print("Total Patients    :", len(oxygen_levels))
    print("Critical Patients :", critical_patients)
    print("Safe Patients     :", safe_patients)
    print("Average Oxygen    :", round(average_oxygen, 2))

    print("=" * 55)


# ==========================================================
# Main Program
# ==========================================================

oxygen_levels = [
    98,
    92,
    88,
    96,
    85,
    99,
    90,
    94,
    87,
    97
]

hospital_patient_monitoring(oxygen_levels)