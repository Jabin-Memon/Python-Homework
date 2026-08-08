import math

print("📐" * 8, "Area Calculator", "📐" * 8)

def circle(r):
    return math.pi * r * r

def square(s):
    return s * s

def rectangle(l, w):
    return l * w

def triangle(b, h):
    return 0.5 * b * h

def trapezoid(a, b, h):
    return 0.5 * (a + b) * h

def sector(r, angle):
    return (angle / 360) * math.pi * r * r

def polygon(n, s):
    return (n * s * s) / (4 * math.tan(math.pi / n))

shape = input(
    "Choose shape (circle, square, rectangle, triangle, trapezoid, sector, polygon): "
).lower()

if shape == "circle":
    r = float(input("Enter radius: "))
    print("Area =", circle(r))

elif shape == "square":
    s = float(input("Enter side: "))
    print("Area =", square(s))

elif shape == "rectangle":
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print("Area =", rectangle(l, w))

elif shape == "triangle":
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print("Area =", triangle(b, h))

elif shape == "trapezoid":
    a = float(input("Enter first parallel side: "))
    b = float(input("Enter second parallel side: "))
    h = float(input("Enter height: "))
    print("Area =", trapezoid(a, b, h))

elif shape == "sector":
    r = float(input("Enter radius: "))
    angle = float(input("Enter angle in degrees: "))
    print("Area =", sector(r, angle))

elif shape == "polygon":
    n = int(input("Enter number of sides: "))
    s = float(input("Enter length of each side: "))
    print("Area =", polygon(n, s))

else:
    print("Invalid shape!")