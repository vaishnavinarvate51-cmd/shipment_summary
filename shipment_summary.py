import csv
import os


def ensure_orders_csv(filename):
    # Create sample orders.csv data if the file is not already in the online compiler directory
    if not os.path.exists(filename):
        rows = [
            ["order_id", "warehouse", "item", "quantity", "unit_price", "status"],
            ["1001", "Chennai", "Storage Box", "100", "12", "Shipped"],
            ["1002", "Pune", "Kitchen Towel", "500", "2", "Shipped"],
            ["1003", "Chennai", "Ceramic Vase", "40", "85", "Pending"],
            ["1004", "Madurai", "Storage Box", "60", "12", "Cancelled"],
            ["1005", "Pune", "Ceramic Vase", "25", "85", "Shipped"],
            ["1006", "Chennai", "Kitchen Towel", "300", "2", "Shipped"],
            ["1007", "Madurai", "Ceramic Vase", "10", "85", "Pending"],
            ["1008", "Pune", "Storage Box", "80", "12", "Shipped"],
            ["1009", "Chennai", "Kitchen Towel", "200", "2", "Pending"],
        ]
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(rows)


def load_orders(filename):
    # Open the CSV file and read each row as a dictionary using csv.DictReader
    orders = []
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            orders.append(row)
    return orders


def calculate_metrics(orders):
    # Initialize dictionaries by warehouse and a counter for cancelled orders
    shipped_revenue = {}
    pending_counts = {}
    cancelled_count = 0

    # Process each order row based on its status
    for order in orders:
        warehouse = order["warehouse"].strip()
        status = order["status"].strip()
        quantity = int(order["quantity"])
        unit_price = float(order["unit_price"])

        # Ensure every warehouse appears in both result dictionaries
        shipped_revenue.setdefault(warehouse, 0)
        pending_counts.setdefault(warehouse, 0)

        # Add revenue for shipped orders, count pending by warehouse, or count cancelled orders
        if status == "Shipped":
            shipped_revenue[warehouse] += quantity * unit_price
        elif status == "Pending":
            pending_counts[warehouse] += 1
        elif status == "Cancelled":
            cancelled_count += 1

    return shipped_revenue, pending_counts, cancelled_count


def format_number(value):
    # Display whole numbers cleanly without trailing .0 and round decimals to two places
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.2f}"


def find_top_pending_warehouse(pending_counts):
    # Find the warehouse with the highest number of pending orders
    best_warehouse = ""
    best_count = -1
    for warehouse in sorted(pending_counts.keys()):
        if pending_counts[warehouse] > best_count:
            best_count = pending_counts[warehouse]
            best_warehouse = warehouse
    return best_warehouse, best_count


def build_report(shipped_revenue, pending_counts, cancelled_count):
    # Build the required report lines in exact order with warehouses sorted alphabetically
    lines = ["Shipped revenue by warehouse:"]

    total_shipped_revenue = 0
    for warehouse in sorted(shipped_revenue.keys()):
        revenue = shipped_revenue[warehouse]
        total_shipped_revenue += revenue
        lines.append(f"{warehouse}: Rs {format_number(revenue)}")

    lines.append(f"Orders cancelled: {cancelled_count}")

    top_warehouse, top_pending_count = find_top_pending_warehouse(pending_counts)
    lines.append(f"Warehouse with most pending orders: {top_warehouse} ({top_pending_count})")

    lines.append(f"Total shipped revenue: Rs {format_number(total_shipped_revenue)}")
    return lines


def save_report(filename, lines):
    # Save each report line on its own line in summary.txt
    with open(filename, mode="w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


def main():
    orders_file = "orders.csv"
    summary_file = "summary.txt"

    # Make sure orders.csv exists when running in an online compiler
    ensure_orders_csv(orders_file)

    # Read orders, compute totals, build lines, print output, and write summary.txt
    orders = load_orders(orders_file)
    shipped_revenue, pending_counts, cancelled_count = calculate_metrics(orders)
    report_lines = build_report(shipped_revenue, pending_counts, cancelled_count)

    # Print each line to standard output
    for line in report_lines:
        print(line)

    # Write the same lines to summary.txt
    save_report(summary_file, report_lines)


if __name__ == "__main__":
    main()
