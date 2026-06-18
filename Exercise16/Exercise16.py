# ==========================================================
# Exercise 16 : Employee Salary Analysis
# ==========================================================
# Objective:
# Analyze employee salary records.
#
# Tasks:
# 1. Calculate Payroll
# 2. Find Top Earners
# 3. Find Salary Range
# 4. Calculate Salary Variance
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


def employee_salary_analysis(salaries):

    # -----------------------------
    # Total Payroll
    # -----------------------------
    total_payroll = sum(salaries)

    # -----------------------------
    # Top Earner
    # -----------------------------
    highest_salary = max(salaries)

    top_employee = salaries.index(highest_salary) + 1

    # -----------------------------
    # Salary Range
    # -----------------------------
    lowest_salary = min(salaries)

    salary_range = highest_salary - lowest_salary

    # -----------------------------
    # Salary Variance
    # -----------------------------
    mean_salary = total_payroll / len(salaries)

    variance = round(
        sum((salary - mean_salary) ** 2
            for salary in salaries)
        / len(salaries),
        2
    )

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_salaries = sorted(salaries)

    descending_salaries = sorted(
        salaries,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Total Payroll", total_payroll],
        ["Highest Salary", highest_salary],
        ["Lowest Salary", lowest_salary],
        ["Salary Range", salary_range],
        ["Salary Variance", variance]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      EMPLOYEE SALARY REPORT")
    print("=" * 60)

    print("Total Payroll :", total_payroll)

    print("Highest Salary :", highest_salary)

    print("Top Employee Number :", top_employee)

    print("Lowest Salary :", lowest_salary)

    print("Salary Range :", salary_range)

    print("Salary Variance :", variance)

    print("\nAscending Salaries")
    print(ascending_salaries)

    print("\nDescending Salaries")
    print(descending_salaries)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise16_report.csv"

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

    plt.bar(
        range(1, len(salaries) + 1),
        salaries
    )

    plt.title("Employee Salary Analysis")

    plt.xlabel("Employee Number")

    plt.ylabel("Salary")

    graph_file = "exercise16_graph.png"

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

    print("Total Employees :", len(salaries))
    print("Total Payroll   :", total_payroll)
    print("Highest Salary  :", highest_salary)
    print("Lowest Salary   :", lowest_salary)
    print("Salary Range    :", salary_range)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

employee_salaries = [
    30000,
    45000,
    50000,
    60000,
    55000,
    70000,
    48000,
    52000,
    65000,
    75000
]

employee_salary_analysis(employee_salaries)