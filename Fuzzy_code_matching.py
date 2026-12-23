# The part codes in the catalog, and a code as the desk typed it.
# The tests also try other values here, so keep these lines.
catalog = ['HSE-210', 'VLV-330', 'PMP-450']
typed_code = "VLV-33O"
suggestion = ""
candidates = []

# Your code below: suggestion, then print it.
for code in catalog:
    count = 0
    if len(code) == len(typed_code):
        for i in range(len(code)):
            if typed_code[i] != code[i]:
                count += 1
        if count == 1:
            candidates.append(code)
if len(candidates) == 1:
    suggestion = candidates[0]
elif len(candidates) == 0 or len(candidates) >= 2:
    suggestion = None
print(f'Did you mean: {suggestion}')

