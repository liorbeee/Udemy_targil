# The river levels in cm, every 10 minutes, and the biggest jump that is still a normal reading.
# The tests also try other values here, so keep these lines.
levels = [212, 214, 390, 215, 213, 40, 216]
spike_threshold = 20

# Your code below: fix the colleague's script, so the flood warning gets every valid reading.
valid_levels = [levels[0]]
previous = levels[0]
for level in levels[1:]:
    if abs(level - previous) <= spike_threshold:
        valid_levels.append(level)
        previous = level
    else:
        previous = valid_levels[-1]
print(valid_levels)

