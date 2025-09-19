def calculate(operation, first_num, second_num):
    if (operation == "addition"):
        return first_num + second_num
    elif (operation == "subtract"):
        return first_num - second_num
    else:
        return;

in1 = int(input("What's your first num? "))
in2 = int(input("What's your seocnd  num? "))


add_operation = calculate("addition", in1, in2)

sub_operation = calculate("subtract", in1, in2)

finale = f"Your sum is {add_operation} and Your difference is {sub_operation}"
print(finale)
