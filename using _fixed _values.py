# WeatherModel_V1.py

# Stage 1: Hard-coded quadratic solution
a = 0.5
b = 2.3
c = 28
day = 5

temperature = a * day ** 2 + b * day + c
print(f"Predicted temperature on day {day} is {temperature:.2f}°C")
