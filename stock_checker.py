import csv

stock_items = []

with open("stock.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stock_items.append(row)

print(stock_items)
for item in stock_items:

    quantity = int(item["current_quantity"])
    threshold = int(item["reorder_threshold"])

    if quantity < threshold:
        print(item["item_name"], "needs restocking")
        restock_list = []

for item in stock_items:

    quantity = int(item["current_quantity"])
    threshold = int(item["reorder_threshold"])

    if quantity < threshold:
        restock_list.append(item)
        print("\nRESTOCK REPORT")
print("-" * 30)

for item in restock_list:

    print("Item:", item["item_name"])
    print("Current:", item["current_quantity"])
    print("Threshold:", item["reorder_threshold"])
    print("-" * 30)
    
    
if quantity < threshold * 0.25:
    priority = "Critical"
else:
    priority = "Low"

    