# ==========================================================
# Exercise 12 : AI Exam Difficulty Analysis
# ==========================================================
# Objective:
# Analyze marks of students and determine exam difficulty.
#
# Tasks:
# 1. Calculate Mean
# 2. Calculate Median
# 3. Calculate Mode
# 4. Determine Difficulty Level
# 5. Find Pass Percentage
#
# Bonus:
# - Nested Lists
# - Sorting
# - CSV Export
# - Matplotlib Visualization
# - Summary Report
# ==========================================================

import csv
import statistics
import matplotlib.pyplot as plt


def exam_difficulty_analysis(marks):

    # -----------------------------
    # Mean
    # -----------------------------
    mean_marks = round(
        statistics.mean(marks),
        2
    )

    # -----------------------------
    # Median
    # -----------------------------
    median_marks = statistics.median(marks)

    # -----------------------------
    # Mode
    # -----------------------------
    try:
        mode_marks = statistics.mode(marks)
    except:
        mode_marks = "No Unique Mode"

    # -----------------------------
    # Pass Percentage
    # Pass Mark = 40
    # -----------------------------
    passed_students = len(
        [m for m in marks if m >= 40]
    )

    pass_percentage = round(
        (passed_students / len(marks)) * 100,
        2
    )

    # -----------------------------
    # Difficulty Level
    # -----------------------------
    if mean_marks >= 70:
        difficulty = "Easy"

    elif mean_marks >= 50:
        difficulty = "Moderate"

    else:
        difficulty = "Difficult"

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_marks = sorted(marks)

    descending_marks = sorted(
        marks,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Mean", mean_marks],
        ["Median", median_marks],
        ["Mode", mode_marks],
        ["Pass Percentage", pass_percentage],
        ["Difficulty Level", difficulty]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      AI EXAM DIFFICULTY REPORT")
    print("=" * 60)

    print("Mean Marks :", mean_marks)
    print("Median Marks :", median_marks)
    print("Mode :", mode_marks)

    print("\nPass Percentage :", pass_percentage, "%")
    print("Difficulty Level :", difficulty)

    print("\nAscending Marks")
    print(ascending_marks)

    print("\nDescending Marks")
    print(descending_marks)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise12_report.csv"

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

    plt.hist(
        marks,
        bins=10
    )

    plt.title("Student Marks Distribution")

    plt.xlabel("Marks")

    plt.ylabel("Frequency")

    graph_file = "exercise12_graph.png"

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

    print("Total Students :", len(marks))
    print("Mean Marks     :", mean_marks)
    print("Median Marks   :", median_marks)
    print("Pass %         :", pass_percentage)
    print("Difficulty     :", difficulty)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

student_marks = [
    45, 67, 89, 34, 76,
    55, 90, 62, 71, 40,
    58, 83, 29, 95, 67,
    72, 61, 38, 88, 50
]

exam_difficulty_analysis(student_marks)