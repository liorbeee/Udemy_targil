# The customers of each month. A set keeps every name only once.
# The tests also try other values here, so keep these two lines.
last_month = {"Maria", "John", "Sam", "Kumar"}  # קבוצת הלקוחות של החודש הקודם
this_month = {"Maria", "Sam", "Sara", "Max", "Michael"}  # קבוצת הלקוחות של החודש הנוכחי

# Your code below: compare the two months, then print the four lines.
new_customers = sorted(this_month - last_month)  # לקוחות שב-this_month ולא ב-last_month, ממוינים A-Z
print(f"New customers: {new_customers}")  # מדפיס את רשימת הלקוחות החדשים

lost_customers = sorted(last_month - this_month)  # לקוחות שהיו ב-last_month ולא ב-this_month, ממוינים A-Z
print(f"Lost customers: {lost_customers}")  # מדפיס את רשימת הלקוחות שעזבו

returning_customers = sorted(this_month & last_month)  # חיתוך: לקוחות שנמצאים בשני החודשים, ממוינים A-Z
print(f"Returning customers: {returning_customers}")  # מדפיס את רשימת הלקוחות החוזרים

all_customers = sorted(this_month | last_month)  # איחוד: כל הלקוחות משני החודשים ללא כפילויות, ממוין A-Z
print(f"All customers: {all_customers}")  # מדפיס את כל הלקוחות (אם התרגיל דורש כמות במקום/בנוסף, השתמש ב-len(all_customers))