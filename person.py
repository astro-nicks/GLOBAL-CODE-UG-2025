
def get_age():
    age = int(input("What is your age? "))
    return  age

def get_name():
    name = str(input("What is your name? "))
    return name

Name = get_name()
Age  = get_age()
sentence = f"Your name is {Name} and you are {Age} years old."
print(sentence)
