# WeatherModel_V3.py

# Stage 3: Read input from file
with open("input.txt", "r") as f:
    data = f.read().split()

a = float(data[0])
b = float(data[1])
c = float(data[2])
day = int(data[3])

temperature = a * day ** 2 + b * day + c
print(f"Predicted temperature on day {day} is {temperature:.2f}°C")
