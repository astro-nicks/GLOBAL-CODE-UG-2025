yob = int(input("Enter your year of birth: "))
now = 2025
status = "Quite Young" if (now - yob) < 25 else "Quite Old" 
print(status)
