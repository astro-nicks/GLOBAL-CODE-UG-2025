yob = int(input("Enter year of birth: "))
now = 2025


if (now - yob) < 18:
    print ("You are a child.")
elif (now - yob) < 25:
    print ("You are growing")
else:
    print ("You are an adult.")

