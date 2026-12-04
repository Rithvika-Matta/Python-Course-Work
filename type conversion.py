#Type conversions
print("Type convertions")
print("1. Implicit Type conversion ")
n1 =10
n2 = 5.25
n3 = n1 +n2
print(n3)
print(type(n1), type(n2), type(n3))

print("-------------------------------------")
print("2.Explicit Type conversion")
a, b =10, 4
c= a/b
print(c)
print(int(c)) # converting into interger
# After decimal if more then 16 9's it will round


print(int(2.99999999999999))
print("Integer to Another datatype conversion ")
num = 10
print(type(num),num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)
print(float_val, type(float_val))
print(str_val, type(str_val))
print(bool_val,type(bool_val))

# print(list(num)) - TypeError

print("Float to int, string , boolean type conertions")
val = 4.56
print(val,type(val))
int_val = int(val)
print(int_val,type(int_val))
str_val = str(val)
print(str_val, type(str_val))
bool_val = bool(val)
print(bool_val, type(bool_val))

print("String type integer value to int,float,bool,list,tuple , and set type")

s = "4563"
print(s, type(s))
print(int(s))
print(float(s))
print(bool(s))
print(list(s))
print(tuple(s), set(s))


print("-------------------------------------------------")
print("string type str value to list,tuple ,and set type")

s = "Codegnan"
print(s,type(s))
print(bool(s))
print(list(s))
print(tuple(s), set(s))

print("-------------------------------------------------")
print("list type list value to str,tuple ,and set type")

l = [ 1,2,3,4,5]
print(l,type(l))
print(str(l))
print(tuple(l), set(l))


print("-------------------------------------------------")
print("tuple type list value to str,list ,and set type")

t =(1,2,3,4,5)
print(t,type(t))
print(str(t))
print(list(t), set(t))

print("-------------------------------------------------")
print("set type list value to str,tuple ,and list type")

s = { 1,2,3,4,5 }
print(s,type(s))
print(str(s))
print(tuple(s), list(s))






 
