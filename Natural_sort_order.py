files = ["sales_100.csv", "sales_9.csv", "sales_25.csv", "sales_1.csv", "sales_10.csv"]

sortbal = []
for file in files:
    chupfile = file.removesuffix(".csv")
    table, batch = chupfile.rsplit("_", 1)
    batch = int(batch)
    item = (table, batch, file)
    sortbal.append(item)

sorted_tuples = sorted(sortbal)

load_order = []
for load in sorted_tuples:
    load_order.append(load[2])

print(load_order)