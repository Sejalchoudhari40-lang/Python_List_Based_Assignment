# ==========================================================
# Exercise 4 : Population Growth Simulation
# ==========================================================
# Objective:
# Simulate population growth for 100 years.
#
# Tasks:
# 1. Simulate Population for 100 Years
# 2. Calculate Growth Rate Every Year
# 3. Find Year with Maximum Growth
# 4. Find First Year Population Exceeds 1 Million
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


def population_growth_simulation():

    # -----------------------------
    # Initial Population
    # -----------------------------
    initial_population = 100000

    annual_growth_rate = 0.05

    population = [initial_population]

    # -----------------------------
    # Simulate 100 Years
    # -----------------------------
    for year in range(100):

        next_population = int(
            population[-1] * (1 + annual_growth_rate)
        )

        population.append(next_population)

    # -----------------------------
    # Growth Per Year
    # -----------------------------
    yearly_growth = []

    for i in range(1, len(population)):

        growth = population[i] - population[i - 1]

        yearly_growth.append(growth)

    # -----------------------------
    # Maximum Growth
    # -----------------------------
    max_growth = max(yearly_growth)

    year_of_max_growth = (
        yearly_growth.index(max_growth) + 1
    )

    # -----------------------------
    # First Year Above 1 Million
    # -----------------------------
    first_million_year = None

    for i, pop in enumerate(population):

        if pop > 1000000:
            first_million_year = i
            break

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Initial Population", initial_population],
        ["Final Population", population[-1]],
        ["Maximum Growth", max_growth],
        ["Year of Maximum Growth", year_of_max_growth],
        ["First Year Above 1 Million", first_million_year]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 55)
    print("       POPULATION GROWTH REPORT")
    print("=" * 55)

    print("Initial Population :", initial_population)
    print("Final Population   :", population[-1])

    print("Maximum Growth     :", max_growth)

    print("Year of Max Growth :", year_of_max_growth)

    print(
        "First Year Population Exceeds 1 Million :",
        first_million_year
    )

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise4_report.csv"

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
        range(101),
        population,
        marker="o"
    )

    plt.title("Population Growth Simulation")

    plt.xlabel("Year")

    plt.ylabel("Population")

    plt.grid(True)

    graph_file = "exercise4_graph.png"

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

    print("Years Simulated :", 100)

    print("Initial Population :", initial_population)

    print("Final Population :", population[-1])

    print("Maximum Growth :", max_growth)

    print(
        "First Year Above 1 Million :",
        first_million_year
    )

    print("=" * 55)


# ==========================================================
# Main Program
# ==========================================================

population_growth_simulation()