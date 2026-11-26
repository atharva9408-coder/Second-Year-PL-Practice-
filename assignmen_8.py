import math

def calculate_area(radius):
    return math.pi * radius * radius

def calculate_area(length, breadth):
    return length * breadth

def calculate_area(base, height, shape):
    return 0.5 * base * height

radius = float(input("Enter radius of circle: "))
print("Area of Circle =", calculate_area(radius))

length = float(input("\nEnter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))
print("Area of Rectangle =", calculate_area(length, breadth))

base = float(input("\nEnter base of triangle: "))
height = float(input("Enter height of triangle: "))
print("Area of Triangle =", calculate_area(base, height, "triangle"))
