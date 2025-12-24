import math
number = eval(input("Enter a number: "))
number1 = number
numsqrd = number ** 2
if number < 0:
    print("Invalid input.")
else:
    lastdigit = number % 10
    while number != 0:
        lastdigit = number % 10
        number =  number // 10
        lastdigit2 = numsqrd % 10
        numsqrd = numsqrd // 10
        if lastdigit2 == lastdigit:
            valid = True
        else:
            valid = False
            break
    if valid == False:
        print("The number is not a automorphic number.")
    else:
        print("The number is an automorphic number.")