# The export files of tonight's load, like "orders_10.csv": the table name, _, the batch number and ".csv".
# The tests also try other values here, so keep this line.
files = ["orders_10.csv", "payments_2.csv", "orders_2.csv", "customers_12.csv", "orders_1.csv", "customers_3.csv"]
load_order = []
sortbal = []
rows = []
for name in files:
    table = name[:name.find("_")]
    batch_number = int(name[name.find("_") + 1:name.find(".")])
    rows.append([table, batch_number, name])
rows.sort()
 
load_order = []
for table, batch_number, name in rows:
    load_order.append(name)
 
print(load_order)