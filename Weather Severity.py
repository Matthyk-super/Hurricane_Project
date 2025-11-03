# Initialize rain, wind, and day
total_rain = 0.0
total_wind = 0.0
day_count = 0

# Read the first line
data = input()

# The stop of the loop. Only stoping if -1.0 or -1 is entered
while data != "-1.0" and data != "-1":
    # Split the line into rain and wind
    rain, wind = map(float, data.split())
    total_rain += rain
    total_wind += wind
    day_count += 1

    # Read the next line
    data = input()

# The calculations of averages and severity
if day_count > 0:
    avg_rain = total_rain / day_count
    avg_wind = total_wind / day_count
    severity = (avg_rain * 10) + avg_wind

    # Round values to the nearest tenth
    avg_rain = round(avg_rain, 1)
    avg_wind = round(avg_wind, 1)
    severity = round(severity, 1)

    print("The average rain is " + str(avg_rain) + " inches\n")
    print("The average wind is " + str(avg_wind) + " mph\n")
    print("The weather severity for these " + str(day_count) + " readings is:  " + str(severity))
else:
    print("No data entered.")