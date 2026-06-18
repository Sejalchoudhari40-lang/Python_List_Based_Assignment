# ==========================================================
# Exercise 17 : AI-Based Disease Risk Dataset
# ==========================================================
# Objective:
# Analyze BMI values and classify patients.
#
# Tasks:
# 1. Classify Patients
#    - Underweight
#    - Normal
#    - Overweight
#    - Obese
# 2. Count Patients in Each Category
# 3. Generate Health Statistics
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


def disease_risk_analysis(bmi_values):

    # -----------------------------
    # Category Counters
    # -----------------------------
    underweight = 0
    normal = 0
    overweight = 0
    obese = 0

    patient_report = []

    # -----------------------------
    # BMI Classification
    # -----------------------------
    for bmi in bmi_values:

        if bmi < 18.5:
            category = "Underweight"
            underweight += 1

        elif bmi < 25:
            category = "Normal"
            normal += 1

        elif bmi < 30:
            category = "Overweight"
            overweight += 1

        else:
            category = "Obese"
            obese += 1

        patient_report.append(
            [bmi, category]
        )

    # -----------------------------
    # Average BMI
    # -----------------------------
    average_bmi = round(
        sum(bmi_values) / len(bmi_values),
        2
    )

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_bmi = sorted(bmi_values)

    descending_bmi = sorted(
        bmi_values,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Average BMI", average_bmi],
        ["Underweight", underweight],
        ["Normal", normal],
        ["Overweight", overweight],
        ["Obese", obese]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      DISEASE RISK ANALYSIS REPORT")
    print("=" * 60)

    print("Average BMI :", average_bmi)

    print("\nPatient Classification")

    for patient in patient_report:
        print(patient)

    print("\nUnderweight :", underweight)
    print("Normal      :", normal)
    print("Overweight  :", overweight)
    print("Obese       :", obese)

    print("\nAscending BMI")
    print(ascending_bmi)

    print("\nDescending BMI")
    print(descending_bmi)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise17_report.csv"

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
    categories = [
        "Underweight",
        "Normal",
        "Overweight",
        "Obese"
    ]

    counts = [
        underweight,
        normal,
        overweight,
        obese
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(categories, counts)

    plt.title("BMI Category Distribution")

    plt.xlabel("Category")

    plt.ylabel("Number of Patients")

    graph_file = "exercise17_graph.png"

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

    print("Total Patients :", len(bmi_values))
    print("Average BMI    :", average_bmi)
    print("Underweight    :", underweight)
    print("Normal         :", normal)
    print("Overweight     :", overweight)
    print("Obese          :", obese)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

bmi_values = [
    17.2,
    22.5,
    28.1,
    31.4,
    19.8,
    24.2,
    29.5,
    35.1,
    18.0,
    26.7
]

disease_risk_analysis(bmi_values)