# Three columns of a file. The import tool reads every value as text.
# The tests call column_type() with many other columns too.
customer_id = ["1001", "1002", "", "1004"]
balance = ["250", "-40", "", "0"]
city = ["Berlin", "", "Hamburg", "Munich"]

# Your code below: define column_type(values), then print the type of each column.
def column_type(values):
    has_non_empty = False
    all_integers = True
    for val in values:
        if val == "":
            continue
        has_non_empty = True
        if not (val.isdigit() or (val.startswith('-') and val[1:].isdigit())):
            all_integers = False
    if not has_non_empty:
        return "Empty"
  
    if has_non_empty and all_integers:
        return "integer"
    else:
        return "string" 

    
column_type1 = column_type(customer_id)
print(f"1. customer_id: {column_type1}")
column_type1 = column_type(balance)
print(f"2. balance: {column_type1}")
column_type1 = column_type(city)
print(f"3. city: {column_type1}")