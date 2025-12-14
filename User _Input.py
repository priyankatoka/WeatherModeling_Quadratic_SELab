# WeatherModel_V2.py

# Stage 2: Input from user
a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
c = float(input("Enter value for c: "))
day = int(input("Enter the day number: "))

temperature = a * day ** 2 + b * day + c
print(f"Predicted temperature on day {day} is {temperature:.2f}°C")
