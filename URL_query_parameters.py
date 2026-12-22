# One URL from the web log.
# The tests also try other values here, so keep this line.
url = "https://shop.example.com/search?q=shoes&size=42&color=red#reviews"

# Your code below: the search parameters of url in the dictionary parameters, then print it
parameters = {}
if "?" in url:
    query_string = url.split("?")[1].split("#")[0]
    for param in query_string.split("&"):
        key, value = param.split("=")
        parameters[key] = value
else:
    parameters = {} 
print(parameters)   