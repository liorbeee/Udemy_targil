# The values of one customer, in the order of the columns.
# The tests also try other values here, so keep this line.
fields = ["1042", "Scott, Maria", "Berlin", 'The "Best" Shop']

# Your code below: build the CSV line of the customer in line, then print it.
line = ""
for field in fields:
    if '"' in field:
        field = field.replace('"', '""')
    if "," in field or '"' in field:
        field = f'"{field}"'
    line += field + ","
if line.endswith(","):
    line = line[:-1]
print(line) 