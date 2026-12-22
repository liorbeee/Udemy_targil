def percent_change(old, new):
    if old == 0:
        return None  # Return None if old is zero to avoid division by zero
    else:  # Return None if old is zero to avoid division by zero
        change = ((new - old) / old) * 100
        return round(change, 1)
# Two monthly numbers to try your function with.
# The tests call percent_change() with many other numbers too.
last_month = 70
this_month = 100

# Your code below: define percent_change(old, new), then print the change for the two months.
print(f'Change: {percent_change(last_month, this_month)}')