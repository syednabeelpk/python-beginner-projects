#Program to find the area and volume of a circle
import math
radius = float(input("Enter the radius of the circle: "))
length = float(input("Enter the length of the cylinder: "))
area = math.pi * math.pow(radius, 2)
volume = area * length
print("The area of the circle is",area)
print("The volume of the cylinder is",volume)