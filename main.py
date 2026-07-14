# Write a program to understand how the value error exception works?
try:
    number=int(input("what is your number?:"))
    print(number)
except Exception as e:
    print("value error")