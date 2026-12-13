first_name = 'Shivaprasad'
last_name = "V"
full_name = "Shivaprasad V"
country = "India"
city = "Bengaluru"
age = 21
year = 2005
is_married = False
is_true = True
is_light_on = True
person_info = {'firstname':'Shivaprasad',
               'lastname':'V',
               'country':'India',
               'city':'Bengaluru',
               }

print(type(first_name))
print(type(last_name))
print(type(age))
print(type(is_married))
print("First Name Length: ", len(first_name))
print("Second Name Length: ", len(last_name))
print("Are they equal??: ", len(first_name)==len(last_name))

num_one = 5
num_two = 4

total = num_one + num_two
print("Total : ", total)

diff = num_two - num_one
print("Difference : ", diff)

product = num_two * num_one
print("Product : ", product)

division = num_one/num_two
print("Division : ", division)

remainder = num_two % num_one
print("Remainder : ", remainder)

exp = num_one ** num_two
print("Exponent:", exp)

floor_division = num_one // num_two
print("Floor Division:", floor_division)

radius = 30
pi = 3.14

area_of_circle = pi * radius ** 2
print("Area of Circle:", area_of_circle)

circum_of_circle = 2 * pi * radius
print("Circumference of Circle:", circum_of_circle)

radius = float(input("Enter the radius of the circle: "))
area_of_circle = pi * radius ** 2
print("Area of Circle:", area_of_circle)

