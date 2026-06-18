# ==========================================================
# Exercise 10 : Social Media Analytics
# ==========================================================
# Objective:
# Analyze daily likes and engagement data.
#
# Tasks:
# 1. Calculate Growth Percentage
# 2. Find Viral Days
# 3. Find Average Engagement
# 4. Detect Declining Trends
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


def social_media_analytics(likes):

    # -----------------------------
    # Average Engagement
    # -----------------------------
    average_engagement = round(
        sum(likes) / len(likes),
        2
    )

    # -----------------------------
    # Growth Percentage
    # -----------------------------
    growth_percentages = []

    for i in range(1, len(likes)):

        growth = round(
            ((likes[i] - likes[i - 1]) /
             likes[i - 1]) * 100,
            2
        )

        growth_percentages.append(growth)

    # -----------------------------
    # Viral Days
    # Viral = Likes > 1.5 × Average
    # -----------------------------
    viral_days = []

    for day, value in enumerate(likes):

        if value > average_engagement * 1.5:
            viral_days.append(day + 1)

    # -----------------------------
    # Declining Trends
    # -----------------------------
    declining_days = []

    for i in range(1, len(likes)):

        if likes[i] < likes[i - 1]:
            declining_days.append(i + 1)

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_likes = sorted(likes)

    descending_likes = sorted(
        likes,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Average Engagement", average_engagement],
        ["Highest Likes", max(likes)],
        ["Lowest Likes", min(likes)],
        ["Viral Days", len(viral_days)],
        ["Declining Days", len(declining_days)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      SOCIAL MEDIA ANALYTICS REPORT")
    print("=" * 60)

    print("Average Engagement :", average_engagement)

    print("\nGrowth Percentages")
    print(growth_percentages)

    print("\nViral Days")
    print(viral_days)

    print("\nDeclining Trend Days")
    print(declining_days)

    print("\nAscending Likes")
    print(ascending_likes)

    print("\nDescending Likes")
    print(descending_likes)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise10_report.csv"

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
        likes,
        marker="o"
    )

    plt.title("Daily Likes Trend")

    plt.xlabel("Day Number")

    plt.ylabel("Likes")

    plt.grid(True)

    graph_file = "exercise10_graph.png"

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

    print("Total Days :", len(likes))
    print("Average Engagement :", average_engagement)
    print("Highest Likes :", max(likes))
    print("Lowest Likes :", min(likes))
    print("Total Viral Days :", len(viral_days))

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

daily_likes = [
    100,
    120,
    150,
    140,
    300,
    280,
    350,
    330,
    400,
    380,
    450,
    420,
    500,
    480
]

social_media_analytics(daily_likes)