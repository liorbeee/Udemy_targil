# The postal codes from the sign-up form, and the pattern they should have.
# The tests also try other values here, so keep these lines.
postal_codes = ["DE-10115", "DE-5O667", "de-80331", "DE-1011", "DE-20095", "DE-1011"]
#postal_codes = ["de-80331"]
expected_pattern = "AA-99999"
code_pattern = ""
# Your code below: wrong_codes, then print it.
wrong_codes = []
for code in postal_codes:
    code_pattern = ""
    for i in code:
        if i.isalpha():
            code_pattern += "A"
        elif i.isdigit():
            code_pattern += "9"
        else:
            code_pattern += i
    if code_pattern != expected_pattern:
        if code not in wrong_codes:
            wrong_codes.append(code)
print(wrong_codes)