# WeatherModel_V4.py

# Stage 4: Handle multiple day inputs from file
with open("input.txt", "r") as f:
    lines = f.readlines()

# First line has a, b, c
a, b, c = map(float, lines[0].split())

print("Day\tPredicted Temperature (°C)")
for i in range(1, len(lines)):
    day = int(lines[i])
    temperature = a * day ** 2 + b * day + c
    print(f"{day}\t{temperature:.2f}")
