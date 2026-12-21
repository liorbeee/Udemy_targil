# The customers of each month. A set keeps every name only once.
# The tests also try other values here, so keep these two lines.
last_month = {"Maria", "John", "Sam", "Kumar"}
this_month = {"Maria", "Sam", "Sara", "Max", "Michael"}

# Your code below: compare the two months, then print the four lines.
new_customers = sorted(this_month - last_month)
print(f"New customers: {new_customers}")
lost_customers = sorted(last_month - this_month)
print(f"Lost customers: {lost_customers}")
returning_customers = sorted(this_month & last_month)
print(f"Returning customers: {returning_customers}")
all_customers = this_month | last_month
count_all_customers = len(all_customers)
print(f"All customers: {count_all_customers}")
