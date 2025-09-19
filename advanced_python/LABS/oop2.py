class Person:
    def __init__(self, name: str, dob: str, gender: str, status: str):
        self.name = name
        self.dob = dob
        self.gender = gender
        self.status = status

    def speak(self, name):
        print(f"My name is {name}")
    
    def walk(self, name):
        print(f"{name} is walking away")



person1 = Person("Daniel", "2nd April, 1984", "Male", "Single" )
person2 = Person("Ama", "3rd June, 1600", "Female", "Married" )

speaking = person2.speak
speaking(person1.dob)

walking = person1.walk
walking(person2.name)
