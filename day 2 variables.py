print("assign multiple values to multiple variables")
num1, num2, num3 = 10,20,30
print("number1 values num1")
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variables refferences are:",id(num1),id(num2),id(num3))


print("assign single values to multiple variables")
num1, num2, num3 = 10,10,10
print("number1 values num1")
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variables refferences are:",id(num1),id(num2),id(num3))


print("assign single values to multiple variables")
num1, num2, num3 = 257,257,257
print("number1 values num1")
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variables refferences are:",id(num1),id(num2),id(num3))


print("swapping two numbers")
a, b =10, 20
print("before swapping")
print(a,b, id(a), id(b))
a, b=b, a
print(a,b, id(a), id(b))


