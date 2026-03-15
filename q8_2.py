import json
import csv

# Load JSON file
with open("sales.json", "r") as f:
    data = json.load(f)

orders = data["orders"]

rows = []

for order in orders:

    order_id = order["order_id"]
    customer_name = order["customer"]["name"]
    shipping_address = order["shipping_address"]
    country = shipping_address.split(",")[-1].strip()

    total_order_value = 0
    total_items = 0

    # Calculate order totals
    for item in order["items"]:
        total_order_value += item["price"] * item["quantity"]
        total_items += item["quantity"]

    # Discount
    discount = 0
    if total_order_value > 100:
        discount = total_order_value * 0.10

    # Shipping cost
    shipping_cost = total_items * 5

    final_total = total_order_value - discount + shipping_cost

    for item in order["items"]:

        product_name = item["name"]
        price = item["price"]
        quantity = item["quantity"]
        total_value = price * quantity

        row = [
            order_id,
            customer_name,
            product_name,
            price,
            quantity,
            total_value,
            discount,
            shipping_cost,
            final_total,
            shipping_address,
            country
        ]

        rows.append(row)


# Sort by final total
rows.sort(key=lambda x: x[8], reverse=True)


# Write CSV
with open("sales_output.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Order ID",
        "Customer Name",
        "Product Name",
        "Product Price",
        "Quantity Purchased",
        "Total Value",
        "Discount",
        "Shipping Cost",
        "Final Total",
        "Shipping Address",
        "Country Code"
    ])

    writer.writerows(rows)

print("CSV file created: sales_output.csv")