# ==========================================================
# Exercise 15 : Product Rating Analytics
# ==========================================================
# Objective:
# Analyze customer product ratings.
#
# Tasks:
# 1. Calculate Average Rating
# 2. Find Most Frequent Rating
# 3. Generate Rating Distribution
# 4. Identify Highly Rated Products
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
from collections import Counter


def product_rating_analytics(ratings):

    # -----------------------------
    # Average Rating
    # -----------------------------
    average_rating = round(
        sum(ratings) / len(ratings),
        2
    )

    # -----------------------------
    # Most Frequent Rating
    # -----------------------------
    rating_counter = Counter(ratings)

    most_frequent_rating = rating_counter.most_common(1)[0][0]

    # -----------------------------
    # Rating Distribution
    # -----------------------------
    rating_distribution = dict(rating_counter)

    # -----------------------------
    # Highly Rated Products
    # Rating >= 4
    # -----------------------------
    highly_rated = []

    for rating in ratings:

        if rating >= 4:
            highly_rated.append(rating)

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_ratings = sorted(ratings)

    descending_ratings = sorted(
        ratings,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Average Rating", average_rating],
        ["Most Frequent Rating",
         most_frequent_rating],
        ["Highly Rated Products",
         len(highly_rated)],
        ["Total Ratings", len(ratings)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      PRODUCT RATING REPORT")
    print("=" * 60)

    print("Average Rating :", average_rating)

    print(
        "Most Frequent Rating :",
        most_frequent_rating
    )

    print("\nRating Distribution")
    print(rating_distribution)

    print(
        "\nHighly Rated Products :",
        len(highly_rated)
    )

    print("\nAscending Ratings")
    print(ascending_ratings)

    print("\nDescending Ratings")
    print(descending_ratings)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise15_report.csv"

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
        rating_distribution.keys(),
        rating_distribution.values()
    )

    plt.title("Rating Distribution")

    plt.xlabel("Rating")

    plt.ylabel("Frequency")

    graph_file = "exercise15_graph.png"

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

    print("Total Ratings :", len(ratings))
    print("Average Rating :", average_rating)
    print(
        "Most Frequent Rating :",
        most_frequent_rating
    )
    print(
        "Highly Rated Products :",
        len(highly_rated)
    )

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

product_ratings = [
    5, 4, 5, 3, 4,
    5, 2, 4, 5, 3,
    4, 5, 4, 5, 5
]

product_rating_analytics(product_ratings)