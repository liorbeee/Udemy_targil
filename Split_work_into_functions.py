# Today's readings in Celsius, in the order they came in. None means the sensor sent nothing.
# The tests call your functions with many other readings too.
sensor_readings = [21.5, None, -999, 23.0, 22.4, 61.2, 19.8]

# Your code below: define the three functions, then print the clean readings in Celsius and in Fahrenheit.
def is_valid_reading(reading):
    if reading is None or reading < -50 or reading > 60:
        return False
    else:
        return True
def to_fahrenheit(celsius):
    return round(celsius * 9/5, 1) + 32

def clean_readings(readings, unit="C"):
    clean = []
    if unit == "C":
        for reading in readings:
            if is_valid_reading(reading):
                clean.append(reading)
    elif unit == "F":
        for reading in readings:
            if is_valid_reading(reading):
                clean.append(to_fahrenheit(reading))
    return clean

print(clean_readings(sensor_readings, unit="C"))
print( clean_readings(sensor_readings, unit="F"))