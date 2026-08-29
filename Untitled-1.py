print ("This is python calculator")

print ("What do you want to Calculate today")
op = (input("Add Sub Divide multiply : "))
num1 = float(input("Please give number 1: "))
num2 = float(input("Please give number 2: "))
if op != "Add" or "Sub" or "multiply" or "Divide":
    exit

if op == "Add"  :
    result = num1 + num2
    
elif op == "Sub" :
    result = num1 - num2
elif op == "Multiply" :
    result = num1 * num2
elif op == "Divide" :
    result = (num1/num2)

else:
    result =("you have entered wrong keyword")
print ("result",result)
print("Thanks for using calculator")

