# Today's tickets as people typed the category, and the categories the daily report shows.
# The tests also try other values here, so keep these two lines.
categories = ["Billing", "login ", "billing", "Shipping", " LOGIN", "billing"]
report_categories = ["billing", "login", "refund"]

# Your code below: count the tickets per category in ticket_counts, then print the report.
ticket_counts = {}
for category in categories:
    category_lower = category.strip().lower()
    if category_lower in ticket_counts:
        ticket_counts[category_lower] += 1
    else:
        ticket_counts[category_lower] = 1

for category in report_categories:
    print(f"{category}: {ticket_counts.get(category, 0)}")