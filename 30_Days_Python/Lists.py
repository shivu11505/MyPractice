empty_list = []

my_list = ["Python", "Java", "C", "HTML", "CSS", "JavaScript"]
print("Length: ", len(my_list))
print("First item: ", my_list[0])
print("Middle item: ", my_list[len(my_list)//2])
print("Last item: ", my_list[-1])

mixed_data_types = ["Shivaprasad", 22, 6.0, False, "Bengaluru, Karnataka, India"]
print(mixed_data_types)

it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print(it_companies)
print("Number of companies:", len(it_companies))
print("First:", it_companies[0])
print("Middle:", it_companies[len(it_companies) // 2])
print("Last:", it_companies[-1])
it_companies[0] = "Meta"
print(it_companies)

it_companies.append("TCS")
print(it_companies)

it_companies.insert(len(it_companies)//2, "Infosys")
print(it_companies)

it_companies[0] = it_companies[0].upper()
print(it_companies)

print("#; ".join(it_companies))

print("Google" in it_companies)

it_companies.sort()
print(it_companies)

it_companies.reverse()
print(it_companies)

print(it_companies[:3])
print(it_companies[-3:])
middle = len(it_companies)//2
if len(it_companies)%2 == 0:
    print(it_companies[middle - 1:middle + 1])
else:
    print(it_companies[middle])

it_companies.pop(0)
print(it_companies)

middle = len(it_companies)//2
if len(it_companies) == 0:
    del it_companies[middle - 1:middle + 1]
else:
    it_companies.pop(middle)
print(it_companies)

it_companies.clear()
print(it_companies)

del it_companies

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']

joined_list = front_end + back_end
print(joined_list)

full_stack = joined_list.copy()

redux_index = full_stack.index("Redux")
full_stack.insert(redux_index + 1, "Python")
full_stack.insert(redux_index + 2, "SQL")
print(full_stack)