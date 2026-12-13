sentence = "thirty " + "days " + "of " + "python"
print(sentence)

sentence = "coding " + "for " + "all "
print(sentence)

company = "Coding for All"

print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[0:6])
print(company.index("Coding"))
print(company.find("Coding"))
print("Coding" in company)
print(company.replace("Coding", "Python"))

sentence = "Python for Everyone"
print(sentence.replace("Everyone", "All"))

print(company.split(" "))
companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(companies.split(", "))

print(company[0])
print(len(company)-1)
print(company[10])

word = "Python For Everyone"
acronym = "".join([i[0] for i in word.split()])
print(acronym)
word = "Coding For All"
acronym = "".join([i[0] for i in word.split()])
print(acronym)

print(company.index("C"))
print(company.index("f"))

text = "Coding For All People"
print(text.rfind("l"))

sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence.find("because"))
print(sentence.rindex("because"))

sentence = "You cannot end a sentence with because because because is a conjunction"
start = sentence.index("because")
end = sentence.index(" is a conjunction")
print(sentence[start:end])

print(sentence.find("because"))
print(sentence[31:55])

print(company.startswith("Coding"))
print(company.endswith("coding"))
text = "   Coding For All    "
print(text.strip())

print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(" # ".join(libraries))

print("I am enjoying this challenge.\nI just wonder what is next.")

print("Name\tAge\tCountry\tCity")
print("Asabeneh\t250\tFinland\tHelsinki")

radius = 10
area = 3.14 * radius ** 2

print(f"The area of a circle with radius {radius} is {area} meters square.")

a = 8
b = 6

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")