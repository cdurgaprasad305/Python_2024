#conditional statements
#if  if..else  elif

#Example1 : Print a person is eligible for vote or not
#  age>=18

# age=20
# if age>=18:
#     print("Eligible for vote")
# else:
#     print("Not eligible for vote")


#Example2

# if True:
#     print("true condition")
# else:
#     print("false condition")

#Example3
# if 1:
#     print("one")
# else:
#     print("Not one")

#Example4  : Find a number is even/odd  num%2=0
# num=10
# if num%2==0:
#     print("Given number is Even")
# else:
#     print("Given number is odd")

#Example5 : if else in single line  ( ternary operator)
# num=10
# print("Even number") if num%2==0 else print("odd number")

#Example6 : if else -  Multiple statements in Single Line
# a=5
# {print("hello"),print("python")} if a>=10 else {print("hi"),print("java")}

#Example 7: Multiple conditions using elif
weekno=10

if weekno==1:
    print("sunday")
elif weekno == 2:
    print("monday")
elif (weekno == 3):
    print("tuesday")
elif weekno == 4:
    print("Wednesday")
elif weekno == 5:
    print("Thurday")
elif weekno == 6:
    print("Friday")
elif weekno == 7:
    print("saturday")
else:
    print("Invalid week number")
