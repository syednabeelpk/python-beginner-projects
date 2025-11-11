at = float(input("Enter the temperature in Fahrenheit: "))#Actual Temperature
v = float(input("Enter the wind speed in miles per hour: "))#Wind speed

twc = 35.74 + (0.6215 * at) - (35.75 * (v ** 0.16)) + (0.4275 * at * (v ** 0.16))
print("The wind chill index is:", twc)
