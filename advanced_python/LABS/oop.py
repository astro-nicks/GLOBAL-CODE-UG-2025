class Account:
    def __init__(self, owner: str, balance = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):
            self.balance = amount

    def withdraw(self, amount: float):
            if amount >= self.balance:
                print("You are poor!!!!!")
            else:
                self.balance -= amount

    def get_balance(self):
            return self.balance
        


account1 = Account("Phillipa", 1000000)
account2 = Account("Dan", 50)
account3 = Account("Koo",)

balance = account1.get_balance
print(balance)

















































































































# """
# - id
# - name
# - gender
# - email
# - program

# + learn 
# + defer
# + drop out
# + defer
# + attend class

# """
# class Student:
#     def __init__(self, id: str, name: str, gender: str, email: str, program: str, attendance: int = 0):
#         self.id = id
#         self.name = name
#         self.gender = gender
#         self.email = email
#         self.program = program
#         self.attendance = attendance




# def attend_class(self):
#     self.attendance += 1






# student1 = Student("12345678", "Akwasi Ndum", "male", "a@school.com", "African Studies")
# student2 = Student("91823128", "Alexander" "male", "test@st.com", "Dance")
# print(student1.program)