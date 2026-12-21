user = {"name": "John", "age": 30, "city": "berlin"}
str_values = []
for val in user.values():
    if isinstance(val, str):
        upper_val = upper_val = val.upper()
        str_values.append(upper_val)
print(str_values)
    
