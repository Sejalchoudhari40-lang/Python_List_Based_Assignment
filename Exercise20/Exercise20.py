# ==========================================================
# Exercise 20 : Multi-Feature Student Dataset
# ==========================================================
# Objective:
# Analyze student records using nested lists.
#
# Tasks:
# 1. Calculate Total Marks
# 2. Calculate Percentage
# 3. Generate Grades
# 4. Find Topper
# 5. Find Subject-wise Highest Marks
# 6. Find Class Average
# 7. Generate Complete Report Card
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


def generate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"


def student_dataset_analysis(students):

    report_cards = []

    topper_name = ""
    topper_percentage = 0

    total_percentages = []

    # ----------------------------------
    # Student Report Card
    # ----------------------------------
    for student in students:

        name = student[0]

        marks = student[1:]

        total = sum(marks)

        percentage = round(total / 3, 2)

        grade = generate_grade(percentage)

        total_percentages.append(percentage)

        if percentage > topper_percentage:

            topper_percentage = percentage

            topper_name = name

        report_cards.append([
            name,
            total,
            percentage,
            grade
        ])

    # ----------------------------------
    # Subject-wise Highest Marks
    # ----------------------------------
    subject1_highest = max(
        student[1] for student in students
    )

    subject2_highest = max(
        student[2] for student in students
    )

    subject3_highest = max(
        student[3] for student in students
    )

    # ----------------------------------
    # Class Average
    # ----------------------------------
    class_average = round(
        sum(total_percentages) /
        len(total_percentages),
        2
    )

    # ----------------------------------
    # Sort by Percentage
    # ----------------------------------
    report_cards.sort(
        key=lambda x: x[2],
        reverse=True
    )

    # ----------------------------------
    # Nested List Results
    # ----------------------------------
    results = [
        ["Topper", topper_name],
        ["Topper Percentage",
         topper_percentage],
        ["Class Average",
         class_average],
        ["Subject1 Highest",
         subject1_highest],
        ["Subject2 Highest",
         subject2_highest],
        ["Subject3 Highest",
         subject3_highest]
    ]

    # ----------------------------------
    # Report
    # ----------------------------------
    print("\n")
    print("=" * 70)
    print("      STUDENT DATASET ANALYSIS REPORT")
    print("=" * 70)

    print("\nREPORT CARDS")

    for report in report_cards:

        print(report)

    print("\nTopper :", topper_name)

    print(
        "Topper Percentage :",
        topper_percentage
    )

    print("\nSubject-wise Highest Marks")

    print("Subject 1 :", subject1_highest)

    print("Subject 2 :", subject2_highest)

    print("Subject 3 :", subject3_highest)

    print("\nClass Average :", class_average)

    # ----------------------------------
    # CSV Export
    # ----------------------------------
    csv_file = "exercise20_report.csv"

    with open(csv_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Name",
                "Total",
                "Percentage",
                "Grade"
            ]
        )

        writer.writerows(report_cards)

    print("\nCSV File Created Successfully")
    print(csv_file)

    # ----------------------------------
    # Graph Generation
    # ----------------------------------
    names = [
        report[0]
        for report in report_cards
    ]

    percentages = [
        report[2]
        for report in report_cards
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        names,
        percentages
    )

    plt.title(
        "Student Percentage Comparison"
    )

    plt.xlabel("Student Name")

    plt.ylabel("Percentage")

    graph_file = "exercise20_graph.png"

    plt.savefig(graph_file)

    plt.close()

    print("Graph Saved Successfully")
    print(graph_file)

    # ----------------------------------
    # Summary Report
    # ----------------------------------
    print("\n")
    print("=" * 70)
    print("SUMMARY REPORT")
    print("=" * 70)

    print("Total Students :", len(students))

    print("Topper :", topper_name)

    print("Topper Percentage :",
          topper_percentage)

    print("Class Average :",
          class_average)

    print("=" * 70)


# ==========================================================
# Main Program
# ==========================================================

students = [

    ["Rahul", 85, 90, 88],

    ["Amit", 72, 80, 75],

    ["Priya", 95, 91, 93],

    ["Sneha", 89, 85, 87],

    ["Rohan", 78, 82, 80]

]

student_dataset_analysis(students)