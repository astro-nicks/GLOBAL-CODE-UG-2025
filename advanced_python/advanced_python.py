'''names = ["sam", "john", "james"]
map_of_names = map(len, names)
print("using maps: ", list(map_of_names))

len_of_names = []
for name in names:
    len_of_names.append(len(name))

print("using loops: " , len_of_names)'''

list_of_ages = [19, 23, 12, 10, 5, 27, 16]

# def vote_age_checker(age):
#     if (age > 18)
#         return True
#     else: 
#         return False


# age_check = []

# for age in list_of_ages:
#     check = vote_age_checker

map_ages = list(filter((lambda age: age >= 18)), list_of_ages)
print(map_ages)