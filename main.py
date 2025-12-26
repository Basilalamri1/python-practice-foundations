import math
import datetime

def add( x , y):
    return x + y

def sub( x, y ):
    return x - y 

def div( x , y ):
    return x / y

def mul( x , y ):
    return x * y 

print("================================")
print("   Welcome to Basil Calculator   ")
print("================================")
 
print(" Select opration ")
print(" 1 add")
print(" 2 sub ")
print(" 3 div")
print(" 4 mul")

while True:
    choice = input(" enter 1 or 2 or 3 or 4 ,,, or you can choice q to quit ")

    if choice == 'q': 
        print(" goodbye!")
        break   

    if choice in ['1', '2', '3', '4']:

        num1 = float(input(" enter your first number "))
        num2 = float(input(" enter your second number "))

        if choice == '1':
            print(" result ", add(num1, num2)) 

        elif choice == '2':
            print(" result ", sub(num1, num2))

        elif choice == '3':
            if num2 == 0:
                print(" cannot divide by zero ")
            else:
                print(" result ", div(num1, num2))

        elif choice == '4':
            print(" result ", mul(num1, num2))

    else:
        print(" invalid choice ")
        continue

date1 = datetime.datetime.now()
print(date1)
