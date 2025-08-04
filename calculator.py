num1= float(input("Enter the first number:"))
num2= float(input("Enter the second number:"))


print("Select operation")
print("1.Add")
print("2:subtract")
print("3:multiply")
print("4:divide")

operation=input("Enter the number corresponding to the operation:")

if operation=="1":
    result=num1 + num2
    print(f"{num1} +{num2}={result}")

elif operation=="2":
    result=num1 - num2
    print(f"{num1} -{num2}={result}")

elif operation=="3":
    result=num1 * num2
    print(f"{num1} *{num2}={result}")

elif operation=="4":
    result=num1 / num2
    print(f"{num1} /{num2}={result}")


    

