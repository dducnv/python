num1,operation,num2,equal,result = input().split()
number1 = int(num1)
number2 = int(num2)
resultInt = int(result)

finalResult = None
if(operation == "+"):
    finalResult = number1 + number2
elif(operation == "-"):
    finalResult = number1 - number2
elif(operation == "*" or operation == "x"):
    finalResult = number1 * number2
elif (operation == "/"):
    finalResult = number1 / number2

if(finalResult == resultInt):
    print("YES")
else:
    print("NO")

