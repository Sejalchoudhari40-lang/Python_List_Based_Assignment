# ==========================================================
# Exercise 8 : AI Recommendation Engine
# ==========================================================
# Objective:
# Analyze movie ratings and generate recommendations.
#
# Tasks:
# 1. Find Highest Rated Movies
# 2. Recommend Top 5 Movies
# 3. Remove Duplicate Ratings
# 4. Calculate Average Rating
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


def recommendation_engine(movie_ratings):

    # -----------------------------
    # Remove Duplicate Ratings
    # -----------------------------
    unique_ratings = list(set(movie_ratings))

    # -----------------------------
    # Highest Rating
    # -----------------------------
    highest_rating = max(unique_ratings)

    # -----------------------------
    # Top 5 Recommendations
    # -----------------------------
    top_5_movies = sorted(
        unique_ratings,
        reverse=True
    )[:5]

    # -----------------------------
    # Average Rating
    # -----------------------------
    average_rating = round(
        sum(movie_ratings) / len(movie_ratings),
        2
    )

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_ratings = sorted(unique_ratings)

    descending_ratings = sorted(
        unique_ratings,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Highest Rating", highest_rating],
        ["Average Rating", average_rating],
        ["Unique Ratings", len(unique_ratings)],
        ["Total Ratings", len(movie_ratings)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      AI RECOMMENDATION REPORT")
    print("=" * 60)

    print("Highest Rating :", highest_rating)

    print("\nTop 5 Recommended Ratings")
    print(top_5_movies)

    print("\nAverage Rating :", average_rating)

    print("\nUnique Ratings")
    print(unique_ratings)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise8_report.csv"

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
        range(len(unique_ratings)),
        sorted(unique_ratings)
    )

    plt.title("Movie Ratings Analysis")

    plt.xlabel("Movie Index")

    plt.ylabel("Rating")

    graph_file = "exercise8_graph.png"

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

    print("Total Ratings :", len(movie_ratings))
    print("Unique Ratings :", len(unique_ratings))
    print("Highest Rating :", highest_rating)
    print("Average Rating :", average_rating)

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

movie_ratings = [
    4.5, 4.8, 5.0, 4.2,
    4.8, 3.9, 4.6, 5.0,
    4.7, 4.3, 4.9, 4.4
]

recommendation_engine(movie_ratings)