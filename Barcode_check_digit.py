# The codes the scanner read, in scan order.
# The tests call your functions with many other codes too.
scans = ["4006381333931", "AAAAA", "12345678900-0", "4006381833931", "5901234123457", "590123412345", "2000000000060", "40063813339A1"]

# Your code below: define check_digit(first_12) and is_valid(code), then invalid_scans.
def check_digit(first_12):
    total = 0
    for i in range(12):
        digit = int(first_12[i])
        if i % 2 == 0:
            total += digit* 1
        else:
            total += digit * 3
    check_digit_value = (10 - (total % 10)) % 10
    return int(check_digit_value)

def is_valid(code):
    if len(code) != 13 or not code.isdigit():
        return False
    first_12 = code[:12]
    expected_check_digit = check_digit(first_12)
    actual_check_digit = int(code[12])
    if expected_check_digit != actual_check_digit:
        return False
    else:
        return True

invalid_scans = []
for code in scans:
    if not is_valid(code):
        invalid_scans.append(code)
print(invalid_scans)