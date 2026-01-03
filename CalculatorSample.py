#calculator, with addition, subtraction, multiplication, and division
#asks user for two numbers, cast to type int to ensure that both user inputs are numbers
number_first = int(input("Type any number:"))
number_second = int(input("Type another number:"))

#user chooses an operation
useroperation_choice = input("Choose an operation: /, *, +, -")

#defining addition function
def addition(number_first, number_second):
        return number_first + number_second

#defining subtraction function
def subtraction(number_first, number_second):
    return number_first - number_second

#defining multiplication function
def multiplication(number_first, number_second):
    return (number_first)*(number_second)

#defining division function
def division(number_first, number_second):
    return (number_first)/(number_second)

#if conditions based on user operation input
if useroperation_choice == "+":
    addition_result = addition(number_first, number_second)
    print(addition_result)

elif useroperation_choice == "-":
    subtraction_result = subtraction(number_first, number_second)
    print(subtraction_result)

elif useroperation_choice == "*":
    multiplication_result = multiplication(number_first, number_second)
    print(multiplication_result)


elif useroperation_choice == "/":
#check to prevent division by zero
    if number_second == 0:
        print("Cannot divide by zero, enter a different number.")
    else:
        division_result = division(number_first, number_second)
        print(division_result)

#in case of invalid user input
else:
    print("I didn't understand that, enter a number, another number then an operation.")
        
