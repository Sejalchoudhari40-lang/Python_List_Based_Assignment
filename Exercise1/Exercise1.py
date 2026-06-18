# ==========================================================
# Exercise 1 : Student Performance Analyzer
# ==========================================================
# Objective:
# Analyze student marks using Python Lists.
#
# Tasks:
# 1. Find Highest Mark
# 2. Find Lowest Mark
# 3. Calculate Average Mark
# 4. Count Students Above Average
# 5. Count Students Scoring Above 90
# 6. Display Top 10 Students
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


def student_performance_analyzer(marks):

    # -----------------------------
    # Basic Analysis
    # -----------------------------
    highest_mark = max(marks)
    lowest_mark = min(marks)
    average_mark = sum(marks) / len(marks)

    students_above_average = len(
        [mark for mark in marks if mark > average_mark]
    )

    students_above_90 = len(
        [mark for mark in marks if mark > 90]
    )

    top_10_marks = sorted(marks, reverse=True)[:10]

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Highest Mark", highest_mark],
        ["Lowest Mark", lowest_mark],
        ["Average Mark", round(average_mark, 2)],
        ["Students Above Average", students_above_average],
        ["Students Above 90", students_above_90]
    ]

    # -----------------------------
    # Sorted Records
    # -----------------------------
    ascending_marks = sorted(marks)

    descending_marks = sorted(
        marks,
        reverse=True
    )

    # -----------------------------
    # Console Report
    # -----------------------------
    print("\n")
    print("=" * 50)
    print("      STUDENT PERFORMANCE REPORT")
    print("=" * 50)

    print(f"Highest Mark              : {highest_mark}")
    print(f"Lowest Mark               : {lowest_mark}")
    print(f"Average Mark              : {average_mark:.2f}")
    print(f"Students Above Average    : {students_above_average}")
    print(f"Students Scoring Above 90 : {students_above_90}")

    print("\nTop 10 Marks")
    print(top_10_marks)

    print("\nAscending Order")
    print(ascending_marks)

    print("\nDescending Order")
    print(descending_marks)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise1_report.csv"

    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        for row in results:
            writer.writerow(row)

    print("\nCSV File Created Successfully")
    print("File Name:", csv_file)

    # -----------------------------
    # Graph Generation
    # -----------------------------
    plt.figure(figsize=(8, 5))

    plt.plot(
        range(1, len(marks) + 1),
        marks,
        marker="o"
    )

    plt.title("Student Marks Analysis")
    plt.xlabel("Student Number")
    plt.ylabel("Marks")

    plt.grid(True)

    graph_file = "exercise1_graph.png"

    plt.savefig(graph_file)

    print("Graph Saved Successfully")
    print("Graph File:", graph_file)

    # -----------------------------
    # Summary Report
    # -----------------------------
    print("\n")
    print("=" * 50)
    print("SUMMARY REPORT")
    print("=" * 50)

    print(
        f"Total Students : {len(marks)}"
    )

    print(
        f"Highest Mark : {highest_mark}"
    )

    print(
        f"Lowest Mark : {lowest_mark}"
    )

    print(
        f"Average Mark : {average_mark:.2f}"
    )

    print(
        f"Top Score : {top_10_marks[0]}"
    )

    print("=" * 50)


# ==========================================================
# Main Program
# ==========================================================

student_marks = [
    78, 95, 88, 67, 91,
    84, 99, 73, 90, 92,
    85, 76, 89, 94, 81
]

student_performance_analyzer(student_marks)