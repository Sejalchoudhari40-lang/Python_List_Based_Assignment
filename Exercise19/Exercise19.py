# ==========================================================
# Exercise 19 : Smart Inventory Analysis
# ==========================================================
# Objective:
# Analyze inventory data and identify stock status.
#
# Tasks:
# 1. Identify Low Stock Items
# 2. Calculate Inventory Value
# 3. Generate Reorder List
# 4. Detect Excess Inventory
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


def inventory_analysis(quantities):

    # -----------------------------
    # Low Stock Items (<20)
    # -----------------------------
    low_stock = []

    for qty in quantities:

        if qty < 20:
            low_stock.append(qty)

    # -----------------------------
    # Excess Inventory (>150)
    # -----------------------------
    excess_inventory = []

    for qty in quantities:

        if qty > 150:
            excess_inventory.append(qty)

    # -----------------------------
    # Reorder List
    # -----------------------------
    reorder_list = low_stock

    # -----------------------------
    # Inventory Value
    # Assume ₹100 per item
    # -----------------------------
    inventory_value = sum(quantities) * 100

    # -----------------------------
    # Sorting
    # -----------------------------
    ascending_qty = sorted(quantities)

    descending_qty = sorted(
        quantities,
        reverse=True
    )

    # -----------------------------
    # Nested List Results
    # -----------------------------
    results = [
        ["Total Products", len(quantities)],
        ["Inventory Value", inventory_value],
        ["Low Stock Items", len(low_stock)],
        ["Excess Inventory", len(excess_inventory)]
    ]

    # -----------------------------
    # Report
    # -----------------------------
    print("\n")
    print("=" * 60)
    print("      SMART INVENTORY REPORT")
    print("=" * 60)

    print("Inventory Value : ₹", inventory_value)

    print("\nLow Stock Items")
    print(low_stock)

    print("\nReorder List")
    print(reorder_list)

    print("\nExcess Inventory")
    print(excess_inventory)

    print("\nAscending Quantities")
    print(ascending_qty)

    print("\nDescending Quantities")
    print(descending_qty)

    # -----------------------------
    # CSV Export
    # -----------------------------
    csv_file = "exercise19_report.csv"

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

    plt.bar(
        range(1, len(quantities) + 1),
        quantities
    )

    plt.title("Inventory Quantity Analysis")

    plt.xlabel("Product Number")

    plt.ylabel("Quantity")

    graph_file = "exercise19_graph.png"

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

    print("Total Products   :", len(quantities))
    print("Inventory Value  : ₹", inventory_value)
    print("Low Stock Items  :", len(low_stock))
    print("Excess Inventory :", len(excess_inventory))

    print("=" * 60)


# ==========================================================
# Main Program
# ==========================================================

product_quantities = [
    100,
    20,
    15,
    200,
    8,
    75,
    180,
    12,
    90,
    160
]

inventory_analysis(product_quantities)