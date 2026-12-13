age = 21
height = 6.0
complex_number = 3 +4j

print("Age:", age)
print("Height:", height)
print("Complex Number:", complex_number)

base = float(input("Enter Base: "))
height = float(input("Enter Height: "))
area = 0.5 *  base * height
print("the area of triangle is", area )

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))
perimeter = a + b + c
print("The perimeter of the triangle is", perimeter)

length = float(input("Enter length: "))
width = float(input("Enter width: "))
area = length * width
perimeter = 2 * (length + width)
print("Area of rectangle:", area)
print("Perimeter of rectangle:", perimeter)

pi = 3.14
radius = float(input("Enter radius: "))
area = pi * radius * radius
circumference = 2 * pi * radius
print("Area of circle:", area)
print("Circumference of circle:", circumference)

slope = 2
y_intercept = -2
x_intercept = 2 / slope
print("Slope:", slope)
print("X-intercept:", x_intercept)
print("Y-intercept:", y_intercept)

print("on" in "python" and "on" in "dragon")

sentence = "I hope this course is not full of jargon"
print("jargon" in sentence)

print("on" not in "dragon" and "on" not in "python")

word = "python"

length = len(word)
length_float = float(length)
length_string = str(length)
print("Length:", length)
print("Float:", length_float)
print("String:", length_string)
print(type(length_float))
print(type(length_string))

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


for i in range(1, 6):
    print(i, i**0, i**1, i**2, i**3)