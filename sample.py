from collections import Counter
from idlelib.replace import replace

# Replace function
"""
# ---------------------------------
usr_str = "Hi I am Gandhi, I stay in Gandhi Nagar and studied in Gandhi High School"
rl_str = usr_str.replace("Gandhi", "Ram", 2)
print(rl_str)

# OP:
# Hi I am Ram, I stay in Ram Nagar and studied in Gandhi High SchoolSchool
# ---------------------------------
my_st = "Hyderabad"
ch = my_st.replace("d", "p", 1)
print("Original String: ", my_st)
print("After replacing the characters in the String d with p for 1 occurrence :", ch)
print("Printing the set of Characters from the string: ", my_st[0:4])
# OP:
# Original String: Hyderabad
# After replacing the characters in the String d with p for 1 occurrence: Hyperabad
# Printing the set of Characters from the string:  Hyde

# ---------------------------------
"""

# swapping two numbers with using third variable
"""
a = 10
b = 20
print("---Before swapping---")
print("a:", a)
print("b:", b)

c = b
b = a
a = c
print("---After swapping---")
print("a: ", a)
print("b: ", b)

# OP:
# ---Before swapping---
# a: 10
# b: 20
# ---After swapping---
# a:  20
# b:  10
# ---------------------------------

# swapping two numbers without using third variable
a = 10
b = 20
print("---Before swapping---")
print("a:", a)
print("b:", b)
a = a + b  # a = 30
b = a - b  # b = 10
a = a - b  # a = 20
print("---After swapping---")
print("a: ", a)  # 20
print("b: ", b)  # 10

# OP:
# ---Before swapping---
# a: 10
# b: 20
# ---After swapping---
# a:  20
# b:  10
# ---------------------------------
"""

# ***** 1. Basic Python Coding Questions
"""
# How do you print "Hello, World!" in Python?
print("Hello, World!")

# How do you take user input in Python?
x = input("Enter a value: ")

nu = int(input("Enter a number: "))
if nu == 5:
    print("Number is equal to 5")
elif nu > 5:
    print("Number is greater than 5")
else:
    print("Number is less than 5")

# How do you check if a number is even or odd?
x = int(input("Enter a number:"))
if x % 2 == 0:
    print("Even")
else:
    print("Odd")

# How do you find the largest of three numbers?

a=int(input("Enter value for a :"))
b=int(input("Enter value for b :"))
c=int(input("Enter value for c :"))

if a>b and a>c:
    print("a is greater: ",a)
elif b>c :
    print("b is greater: ",b)
else:
    print("c is greater: ",c)

#* ----How do you reverse a string in Python?

rstr = "Reverse the text string"
print("Original String: ", rstr)
# rstr = rstr[::-1]
# print("Reversed String: ", rstr)
# OP:
# Original String:  Reverse the text string
# Reversed String:  gnirts txet eht esreveR
# ----------OR------------
rstr = "Reverse the text string"
rs = ""
for i in rstr:
    rs = i + rs
print("String Reverse: ", rs)
# # OP:
# Original String:  Reverse the text string
# String Reverse:  gnirts txet eht esreveR

# ---------OR-------------

rswd = "String reverse based on words"
split_str = rswd.split()
print("Original String: ", rswd)
for i in split_str:
    print(i, ":", i[::-1])

# OP:
# Original String:  String reverse based on words
# String : gnirtS
# reverse : esrever
# based : desab
# on : no
# words : sdrow

# ----------------------


#----How do you check if a string is a palindrome?

palstr = "madam"
print("Actual String: ", palstr)
if palstr == palstr[::-1]:
    print("String is Palindrome")
else:
    print("String is not Palindrome")
   
    # OP:
    # Actual String:  madam
    # String is Palindrome
    # ----------------------


How do you check if a number is prime? TODO...
How do you find the factorial of a number? TODO...
How do you generate the Fibonacci sequence up to n terms? TODO...
"""

# *****2. String Manipulation Questions
"""
#----How do you count the number of vowels in a string?
vol_str = "This is a sample text string contains some vowels for user"
vol_set = {"a", "e", "i", "o", "u"}
print("Actual String: ", vol_str)
for i in sorted(vol_set):
    a_occ = vol_str.count(i)
    print(i, ":", a_occ)

# OP:
# Actual String:  This is a sample text string contains some vowels for user
# a : 3
# e : 5
# i : 4
# o : 4
# u : 1


def vol_count(vol_str):
    vol_set = {"a", "e", "i", "o", "u"}
    print("Actual String: ", vol_str)
    for i in sorted(vol_set):
        a_occ = vol_str.count(i)
        print(i, ":", a_occ)


vol_str = "This is a sample user string aeiouaeiou"
spl_str = vol_str.split()
for i in spl_str:
    vol_count(i)

# OP:
# Actual String:  This
# a : 0
# e : 0
# i : 1
# o : 0
# u : 0
# Actual String:  is
# a : 0
# e : 0
# i : 1
# o : 0
# u : 0
# Actual String:  a
# a : 1
# e : 0
# i : 0
# o : 0
# u : 0
# Actual String:  sample
# a : 1
# e : 1
# i : 0
# o : 0
# u : 0
# Actual String:  user
# a : 0
# e : 1
# i : 0
# o : 0
# u : 1
# Actual String:  string
# a : 0
# e : 0
# i : 1
# o : 0
# u : 0
# Actual String:  aeiouaeiou
# a : 2
# e : 2
# i : 2
# o : 2
# u : 2

# How do you remove spaces from a string?

sp_str = "   the quick brown fox jumps over the lazy dog     "
print("Actual String:",sp_str)
print("Modified String:",sp_str.replace(" ", ""))
# .strip(" ") it will remove the space from both side of the string not in between the string

# OP:
# Actual String:    the quick brown fox jumps over the lazy dog     
# Modified String: thequickbrownfoxjumpsoverthelazydog

#---- How do you count the number of words in a string?

sp_str = "the quick brown fox jumps over the lazy dog"

print("Actual String:", sp_str)
print("Total no.of words in string:", len(sp_str.split()))
print("Total no.of characters in string:", len(sp_str.replace(" ", "")))

# OP:
# Actual String: the quick brown fox jumps over the lazy dog
# Total no.of words in string: 9
# Total no.of characters in string: 35

# Inserting space for each word 
import re
text = "thequickbrownfox"
words = ["the", "quick", "brown", "fox"]

# Reconstruct the sentence
pattern = "|".join(words)
print("The Pattern:", pattern)
formatted_text = " ".join(re.findall(pattern, text))
print(formatted_text)

# OP:
# The Pattern: the|quick|brown|fox
# the quick brown fox

#----How do you replace all occurrences of a substring in a string?

rs_str = "test for the replace string to test"
print("Original String: ", rs_str)
rs_str = rs_str.replace("test", "Check")
print("Replaced String: ", rs_str)

# OP:
# Original String:  test for the replace string to test
# Replaced String:  Check for the replace string to Check

#----How do you check if two strings are Paidrams?


#---- How do you convert a string to title case?

str_title = "this is a sample string"
print("Original String:", str_title)
print("Title case String:", str_title.title())

# OP:
# Original String: this is a sample string
# Title case String: This Is A Sample String

#----How do you extract digits from a string?

str1 = "This is a sample string with digits 1234 and some 567 text."
print("Original String: ", str1)

digits = [int(i) for i in str1 if i.isdigit()]
# or

digits = ""
for i in str1:
    if i.isdigit():
        digits = i + digits

print("Digits in the string: ", digits)

# OP:
# Original String:  This is a sample string with digits 1234 and some 567 text.
# Digits in the string:  [1, 2, 3, 4, 5, 6, 7]

#-----How do you remove punctuation from a string?

How do you reverse each word in a given string?
#----How do you find the first non-repeating character in a string? TODO... 
"""

# *****3. List and Tuple Coding Questions
"""
#----How do you find the sum of elements in a list?

usr_li = [1, 2, 3, 4, 5]
print("User list: ", usr_li)
sum1 = 0
for i in usr_li:
    sum1 = sum1 + i
print("Sum of elements in a list: ", sum1)

# OP:
# User list:  [1, 2, 3, 4, 5]
# Sum of elements in a list:  15

#----How do you find the maximum and minimum element in a list?
usr_li = [1, 2, 3, 4, 5, 10, 10.5]
print("User list:", usr_li)
max1 = min1 = usr_li[0]

for i in usr_li:
    if i > max1:
        max1 = i
    if i < min1:
        min1 = i
print("Max of elements in a list:", max1)
print("Min of elements in a list:", min1)

# OP:
# User list: [1, 2, 3, 4, 5, -10, 10.5]
# Max of elements in a list: 10.5
# Min of elements in a list: -10

#----How do you remove duplicates from a list?


usr_li = [1, 2, 3, 4, 5, 10, 10.5, 3, 4, 10.5, 7, 3, 9]
print("User list:", usr_li)
usr_st = set(usr_li)
print("Unique set:", usr_st)

# OP:
# User list: [1, 2, 3, 4, 5, 10, 10.5, 3, 4, 10.5, 7, 3, 9]
# Unique set: {1, 2, 3, 4, 5, 7, 9, 10, 10.5}

p = []
for i in usr_st:
    if usr_li.count(i) > 1:
        p = p + [i]
print("Duplicate elements in the list:", p)

# OP:
# Duplicate elements in the list: [3, 4, 10.5]

#---- How do you find the second largest number in a list?
usr_li = [1, 2, 3, 4, 5, 10, 10.5, 3, 4, 10.5, 7, 3, 9, 10]
print("User list:", usr_li)
ssl = sorted(set(usr_li))
print("Sorted list:", ssl)
max1 = len(ssl)
print("Second largest number:", ssl[max1 - 2])

# OP:
# User list: [1, 2, 3, 4, 5, 10, 10.5, 3, 4, 10.5, 7, 3, 9, 10]
# Sorted list: [1, 2, 3, 4, 5, 7, 9, 10, 10.5]
# Second largest number: 10

#---- How do you merge two lists into one sorted list?

usr_li1 = [1, 2, 3, 4, 5, 10, 10.5, 3, 4, 10.5, 7, 3, 9, 10]
usr_li2 = [10, 20, 30, 4, 5, 10, 10.5, 3, 4, 10.5, 70, 3, 9, 100]

new_lst = usr_li1 + usr_li2
print("User list:", sorted(set(new_lst)))

# OP:
# User list: [1, 2, 3, 4, 5, 7, 9, 10, 10.5, 20, 30, 70, 100]

#----How do you rotate a list by k positions? TODO...


#---- How do you find the most frequent element in a list?

usr_li1 = [1, 2, 2, 3, 3, 4, 5, 10, 3, 10.5, 3, 4, 3, 10.5, 7, 3, 9, 10,1,1,1,1,1,1,11,1]

cl = Counter(usr_li1)
print("All occurrence in the list:", cl)
print("Count of each occurrence of the number:", cl.most_common())
print("Most repeated element and its occurrence:", cl.most_common()[0])
print("Occurrence:", cl.most_common()[0][1])


# OP:
# All occurrence in the list: Counter({1: 8, 3: 6, 2: 2, 4: 2, 10: 2, 10.5: 2, 5: 1, 7: 1, 9: 1, 11: 1})
# Count of each occurrence of the number: [(1, 8), (3, 6), (2, 2), (4, 2), (10, 2), (10.5, 2), (5, 1), (7, 1), (9, 1), (11, 1)]
# Most repeated element and its occurrence: (1, 8)
# Occurrence: 8


#---- How do you convert a list of tuples into a dictionary?


# List of tuples
tuples_list = [("a", 1), ("b", 2), ("c", 3)]

# Convert to dictionary
dictionary = dict(tuples_list)

print(dictionary)
# OP:
# {'a': 1, 'b': 2, 'c': 3}


#---- How do you find common elements in two lists?
usr_li1 = [1, 2, 2, 3, 3, 4, 5, 10, 3, 10.8, 3, 4, 3, 10.5, 7, 3, 9, 10]
usr_li2 = [1, 3, 3, 4, 5, 3, 10.5, 3, 4, 3, 10.5, 7]

counter1 = Counter(usr_li1)
counter2 = Counter(usr_li2)

common_elements = list((counter1 & counter2).elements())
print("Common elements in two list:", common_elements)
# Output: [1, 3, 3, 3, 3, 3, 4, 4, 5, 10.5, 7]

# or
p = []
for i in sorted(set(usr_li1)):
    for j in sorted(set(usr_li2)):
        if i == j:
            p.append(i)
print(p)

# [1, 3, 4, 5, 7, 10.5]


#----How do you flatten a nested list?

def flatten_recursive(nested_list):
    flat_list = []
    for item in nested_list:
        if isinstance(item, list):
            flat_list.extend(flatten_recursive(item))
        else:
            flat_list.append(item)
    return flat_list

nested = [1, [2, [3, 4], 5], 6]
print(flatten_recursive(nested))  # Output: [1, 2, 3, 4, 5, 6]
"""

# *****4. Dictionary and Set Coding Questions
"""
#---- How do you merge two dictionaries?
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

merged = dict1 | dict2
print(merged)  # Output: {'a': 1, 'b': 3, 'c': 4}
# or
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

dict1.update(dict2)
print(dict1)  # Output: {'a': 1, 'b': 3, 'c': 4}


#---- How do you sort a dictionary by values?

my_dict = {"apple": 3, "banana": 1, "cherry": 2, "biscuit": 4}

sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print(sorted_dict)  # Output: {'banana': 1, 'cherry': 2, 'apple': 3, 'biscuit': 4}


sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
print(sorted_dict)  # Output:{'biscuit': 4, 'apple': 3, 'cherry': 2, 'banana': 1}


item_dict = dict(sorted(my_dict.items()))
print("New:", item_dict)

key_dict = sorted(my_dict.keys())
print("New Keys :", key_dict)
# OP:
# New: {'apple': 3, 'banana': 1, 'biscuit': 4, 'cherry': 2}
# New Keys : ['apple', 'banana', 'biscuit', 'cherry']

#---- How do you find the key with the maximum value in a dictionary?

my_dict = {"a": 10, "b": 25, "c": 15}

max_key = max(my_dict, key=my_dict.get)
print(max_key)  # Output: 'b'

my_dict1 = {"a": 10, "b": 25, "c": 15, "d": 25}
max_value = max(my_dict1.values())

max_keys = [key for key, value in my_dict1.items() if value == max_value]
print(max_keys)  # Output: ['b', 'd']

my_dict2 = {"a": 10, "b": 25, "c": 15, "d": 25}
max1 = max(my_dict2)
print("The max value in dict-", max1, ":", my_dict2["d"])

# OP:
# The max value in dict- d : 25


#---- How do you count the occurrences of each character in a string using a dictionary?

from collections import Counter

text = "hello world"
char_count = Counter(text)

print("Dict count collection ", char_count)
# OP:
# Dict count collection  Counter({'l': 3, 'o': 2, 'h': 1, 'e': 1, ' ': 1, 'w': 1, 'r': 1, 'd': 1})


#---- How do you remove a key from a dictionary?

my_dict = {"a": 1, "b": 2, "c": 3}
print("Actual Dictionary", my_dict)
del my_dict["b"]
print("After deleting 'b' in dic", my_dict)  # Output: {'a': 1, 'c': 3}
# OP:
# Actual Dictionary {'a': 1, 'b': 2, 'c': 3}
# After deleting 'b' in dic {'a': 1, 'c': 3}


#---- How do you check if a key exists in a dictionary?


my_dict = {'a': 10, 'b': 20, 'c': 30}

if 'b' in my_dict:
    print("Key exists!")
else:
    print("Key does not exist.")

#---- How do you find the union, intersection, and difference of two sets?

set1 = {1, 2, 3}
set2 = {3, 4, 5}

union_set = set1 | set2
print(union_set)  # Output: {1, 2, 3, 4, 5}

union_set = set1.union(set2)
print(union_set)  # Output: {1, 2, 3, 4, 5}


intersection_set = set1 & set2
print(intersection_set)  # Output: {3}
intersection_set = set1.intersection(set2)
print(intersection_set)  # Output: {3}


difference_set = set1 - set2
print(difference_set)  # Output: {1, 2}
difference_set = set2 - set1
print(difference_set)  # Output: {4, 5}
difference_set = set1.difference(set2)
print(difference_set)  # Output: {1, 2}


symmetric_diff = set1 ^ set2
print(symmetric_diff)  # Output: {1, 2, 4, 5}
symmetric_diff = set1.symmetric_difference(set2)
print(symmetric_diff)  # Output: {1, 2, 4, 5}

#---- How do you find duplicate elements in a list using sets?

my_list = [1, 2, 3, 4, 2, 5, 6, 3, 7, 8, 1]

duplicates = {x for x in my_list if my_list.count(x) > 1}
print(duplicates)  # Output: {1, 2, 3}
p = []
for i in my_list:
    if my_list.count(i) > 1:
        p = p + [i]
print("Duplicate elements in a list: ", set(p))
# OP:
# Duplicate elements in a list:  {1, 2, 3}

# ----How do you convert a list to a set to remove duplicates?

my_list = [1, 2, 3, 4, 2, 5, 6, 3, 7, 8, 1]
unique_set = set(my_list)
print(unique_set)  # Output: {1, 2, 3, 4, 5, 6, 7, 8}

# ----How do you check if two sets are disjoint?

set1 = {1, 2, 3}
set2 = {4, 5, 6}

print(set1.isdisjoint(set2))  # Output: True (No common elements)

set1 = {1, 2, 3}
set2 = {3, 4, 5}

print(set1.isdisjoint(set2))  # Output: False (Common element: 3)


set1 = {1, 2, 3}
set2 = {4, 5, 6}

print(len(set1 & set2) == 0)  # Output: True
# set1 & set2 gives the intersection.
"""

# *****5. Loop and Iteration Coding Questions
"""
# How do you print numbers from 1 to 100 using a loop?

for i in range(1, 101):
    print(i)

i = 1
while i <= 100:
    print(i)
    i += 1


print(*range(1, 101))
# Uses * (unpacking) to print numbers in a single line.


#----- How do you print all even numbers from 1 to 50?

for i in range(2, 51, 2):  # Start at 2, go up to 50, step by 2
    print(i)


for i in range(1, 51):
    if i % 2 == 0:
        print(i)


#----- How do you generate a list of square numbers using a loop?
squares = []
for i in range(1, 11):  # Generate squares from 1² to 10²
    squares.append(i ** 2)

print(squares)  # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


#----- How do you find the sum of digits of a number using a loop?


num = 12345
sum_digits = 0

while num > 0:
    sum_digits += num % 10  # Get last digit
    num //= 10  # Remove last digit

print(sum_digits)  # Output: 15 
# --------- OR ------------

n1 = 0
num_str = "78923"
x = len(num_str)

for i in range(x):
    p = num_str[i : i + 1]  # Mid Function
    n1 = n1 + int(p)
print("Total sum value of numbers:", n1)
# OP:
# Total sum value of numbers: 29

#---- How do you reverse a number using a loop?

r = []
num_str = 78923
print("Actual number:", num_str)

for i in range(len(str(num_str))):
    r.append(num_str % 10)
    num_str = num_str // 10

rs = "".join(map(str,r))
print("Reversed number:", rs)

# OP:
# Actual number: 78923
# Reversed number 32987


num = 12345
reversed_num = int("".join(reversed(str(num))))
print(reversed_num)  # Output: 54321


#----- How do you print a pattern of stars (*)?

n = 4
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
# OP:
#   *
#   ***
#  *****
# *******


#----- How do you iterate over a dictionary using a loop?

my_dict = {"a": 1, "b": 2, "c": 3}

for i in my_dict:
    print(i, my_dict[i])
# OP:
# a 1
# b 2
# c 3

for key, value in my_dict.items():
    print(key, ":", value)
# OP:
# a : 1
# b : 2
# c : 3


#----- How do you iterate over two lists simultaneously?


list1 = [1, 2, 3]
list2 = ["a", "b", "c"]

for i in range(len(list1)):  # Assumes lists are the same length
    print(list1[i], list2[i])
# OP:
# 1 a
# 2 b
# 3 c

list1 = [1, 2, 3, 4, 7]
list2 = ["a", "b", "c"]

for num, char in zip(list1, list2):
    print(num, char)
# OP:
# 1 a
# 2 b
# 3 c

# ✅ zip() pairs elements from both lists and stops at the shortest list.

from itertools import zip_longest

list1 = [1, 2, 3, 4]
list2 = ["a", "b"]

for num, char in zip_longest(list1, list2, fillvalue="-"):
    print(num, char)

# OP:
# 1 a
# 2 b
# 3 -
# 4 -


#----- How do you find numbers divisible by both 3 and 5 in a range?

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

# OP:
# 15
# 30
# 45
# 60
# 75
# 90


for i in range(15, 101, 15):  # Start at 15, step by 15
    print(i)
# OP:
# 15
# 30
# 45
# 60
# 75
# 90

#----- How do you generate a multiplication table for a given number?
for i in range(1, 11):
    print(2, "*", i, "=", 2 * i)

    # 2 * 1 = 2
    # 2 * 2 = 4
    # 2 * 3 = 6
    # 2 * 4 = 8
    # 2 * 5 = 10
    # 2 * 6 = 12
    # 2 * 7 = 14
    # 2 * 8 = 16
    # 2 * 9 = 18
    # 2 * 10 = 20

"""

# *****6. Function Coding Questions
"""
#----- How do you define and call a function in Python?


def greet():
    print("Hello, World!")  # Function definition


greet()  # Function call


def greet(name):
    print("Hello,", name)


greet("Alice")  # Output: Hello, Alice
greet("Bob")  # Output: Hello, Bob


def square(num):
    return num**2  # Returns the square of the number


result = square(5)
print(result)  # Output: 25


def add(a, b):
    return a + b


print(add(3, 5))  # Output: 8


def greet(name="Guest"):
    print("Hello,", name)


greet()  # Output: Hello, Guest
greet("Alice")  # Output: Hello, Alice
# ✅ If no argument is given, it uses the default value "Guest".


def person_info(name, age):
    print(f"Name: {name}, Age: {age}")


person_info(age=25, name="Alice")  # Order doesn't matter


def add_all(*args):
    return sum(args)


print(add_all(1, 2, 3, 4, 5))  # Output: 15
# ✅ *args allows passing multiple arguments as a tuple.


def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


info(name="Alice", age=25, city="New York")

# ✅ **kwargs allows passing multiple named arguments as a dictionary.


def multiply(a, b):
    return a * b


def square(n):
    return multiply(n, n)  # Calls another function


print(square(4))  # Output: 16


#----- How do you return multiple values from a function?


# 1. Using Tuples (Most Common)
def get_coordinates():
    x = 10
    y = 20
    return x, y  # Returns a tuple


cords = get_coordinates()
print(cords)  # Output: (10, 20)
print(cords[0])  # Output: 10
print(cords[1])  # Output: 20


x, y = get_coordinates()
print(x)  # Output: 10
print(y)  # Output: 20

# 2. Using Lists


def get_numbers():
    return [1, 2, 3]


numbers = get_numbers()
print(numbers)  # Output: [1, 2, 3]


# 3. Using Dictionaries (Named Values)


def get_student():
    return {"name": "Alice", "age": 25, "grade": "A"}


student = get_student()
print(student["name"])  # Output: Alice


# 4. Using Data Classes (Python 3.7+)

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int
    grade: str


def get_student():
    return Student("Alice", 25, "A")


student = get_student()
print(student.name)  # Output: Alice


# 5. Using namedtuple (Immutable Alternative to Dict)

from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "grade"])


def get_student():
    return Student("Alice", 25, "A")


student = get_student()
print(student.name)  # Output: Alice


#----- How do you find the GCD (Greatest Common Divisor) of two numbers?


# 1. Using math.gcd() (Recommended)
# Python provides a built-in function in the math module:
import math

a, b = 48, 18
gcd = math.gcd(a, b)
print(gcd)  # Output: 6

# 2. Using Euclidean Algorithm (Recursive)


def gcd_recursive(a, b):
    if b == 0:
        return a
    return gcd_recursive(b, a % b)


print(gcd_recursive(48, 18))  # Output: 6


# 3. Using Euclidean Algorithm (Iterative)


def gcd_iterative(a, b):
    while b:
        a, b = b, a % b
    return a


print(gcd_iterative(48, 18))  # Output: 6


# 4. Using functools.reduce() for Multiple Numbers
# If you need to find the GCD of more than two numbers:


from functools import reduce
import math

numbers = [48, 18, 30]
gcd_multiple = reduce(math.gcd, numbers)
print(gcd_multiple)  # Output: 6


#----- How do you find the LCM (Least Common Multiple) of two numbers?


# 1. Using math.lcm() (Python 3.9+) ✅ Recommended
import math

a, b = 12, 18
lcm = math.lcm(a, b)
print(lcm)  # Output: 36


# 2. Using the Formula: LCM(a, b) = (a * b) // GCD(a, b)

import math


def lcm(a, b):
    return (a * b) // math.gcd(a, b)


print(lcm(12, 18))  # Output: 36


# 3. Using functools.reduce() for Multiple Numbers
# To find the LCM of multiple numbers, use reduce():


from functools import reduce
import math


def lcm(a, b):
    return (a * b) // math.gcd(a, b)


numbers = [12, 18, 24]
lcm_multiple = reduce(lcm, numbers)
print(lcm_multiple)  # Output: 72

#----- How do you write a recursive function for factorial?


def factorial(n):
    if n == 0 or n == 1:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case


print(factorial(5))  # Output: 120
# OR

import math

print(math.factorial(5))  # Output: 120


#----- How do you write a recursive function for Fibonacci?

def fibonacci_iterative(n):
    if n <= 0:
        return "Invalid input"
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return a

print(fibonacci_iterative(6))  # Output: 5

#----- How do you implement a function to check for a prime number?

def is_prime(n):
    if n < 2:
        return False  # 0 and 1 are not prime
    for i in range(2, n):
        if n % i == 0:
            return False  # Found a divisor, not prime
    return True


print(is_prime(11))  # Output: True
print(is_prime(10))  # Output: False

#----- How do you pass a list to a function and modify it?

def modify_list(lst):
    lst.append(4)  # Adding an element to the list
    lst[0] = 99  # Modifying an existing element


my_list = [1, 2, 3]
modify_list(my_list)
print(my_list)  # Output: [99, 2, 3, 4]

#----- How do you write a lambda function to multiply two numbers?

multiply = lambda x, y: x * y
print(multiply(5, 3))  # Output: 15


# lambda x, y: x * y → A function that takes two arguments (x, y) and returns their product.
# Equivalent to:

def multiply(x, y):
    return x * y


#----- How do you use the map(), filter(), and reduce() functions?

# 1. map() – Apply a Function to Each Element
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))

print(squared)  # Output: [1, 4, 9, 16, 25]


# 2. filter() – Select Elements That Meet a Condition
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))

print(evens)  # Output: [2, 4, 6]


# 3. reduce() – Apply a Function to Reduce an Iterable to a Single Value

from functools import reduce

numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)

print(product)  # Output: 120 (1*2*3*4*5)

"""

# *****7. File Handling Coding Questions
"""
#----- How do you read a file in Python?


# 1. Reading the Entire File (read())
with open("example.txt", "r") as file:
    content = file.read()

print(content)  # Outputs the entire file content


# 2. Reading Line by Line (readline())
with open("example.txt", "r") as file:
    line = file.readline()
    while line:
        print(line.strip())  # `.strip()` removes newline characters
        line = file.readline()

# 3. Reading All Lines into a List (readlines())
with open("example.txt", "r") as file:
    lines = file.readlines()

print(lines)  # Output: ['First line\n', 'Second line\n', ...]


# 4. Iterating Over Lines (Most Efficient for Large Files)

with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # Process each line without loading everything into memory

# 5. Reading a File in Binary Mode (rb)

with open("example.jpg", "rb") as file:
    binary_data = file.read()


# 6. Handling File Not Found Errors

try:
    with open("example.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")

#----- How do you write data to a file?


# 1. Writing to a File ("w") – Overwrites Existing Content

with open("example.txt", "w") as file:
    file.write("Hello, world!\n")
    file.write("This is a new line.\n")

print("Data written successfully!")


# 2. Appending to a File ("a") – Keeps Existing Contnt

with open("example.txt", "a") as file:
    file.write("Appending this line.\n")

print("Data appended successfully!")


# 3. Writing Multiple Lines (writelines())

lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("example.txt", "w") as file:
    file.writelines(lines)

# 4. Writing Binary Data ("wb")

binary_data = b"Some binary content"

with open("example.bin", "wb") as file:
    file.write(binary_data)


# 5. Handling File Writing Errors

try:
    with open("example.txt", "w") as file:
        file.write("Safe writing example.\n")
except IOError:
    print("Error writing to file!")


# Example: Writing JSON Data

import json

data = {"name": "Alice", "age": 25}

with open("data.json", "w") as file:
    json.dump(data, file)

print("JSON data written successfully!")
# ✅ Best for: Writing structured data.


#----- How do you append data to an existing file?


# 1. Using "a" Mode (Append)

with open("example.txt", "a") as file:
    file.write("This is a new line added.\n")

print("Data appended successfully!")


# 2. Appending Multiple Lines Using writelines()

lines = ["New line 1\n", "New line 2\n"]

with open("example.txt", "a") as file:
    file.writelines(lines)

print("Multiple lines appended successfully!")


# 3. Handling Errors Gracefully

try:
    with open("example.txt", "a") as file:
        file.write("Appending with error handling.\n")
except IOError:
    print("Error writing to file!")


# 4. Appending to a File in Binary Mode ("ab")

binary_data = b"\nNew binary data"

with open("example.bin", "ab") as file:
    file.write(binary_data)

print("Binary data appended successfully!")



#----- How do you count the number of lines in a file?

# 1. Using a Loop (Efficient for Large Files)

with open("example.txt", "r") as file:
    line_count = sum(1 for line in file)

print(f"Total lines: {line_count}")

# 2. Using readlines() (Loads All Lines)

with open("example.txt", "r") as file:
    lines = file.readlines()

print(f"Total lines: {len(lines)}")


# 3. Using enumerate() (Readable & Efficient)

with open("example.txt", "r") as file:
    for line_count, _ in enumerate(file, start=1):
        pass

print(f"Total lines: {line_count}")


# 4. Handling File Not Found Errors

try:
    with open("example.txt", "r") as file:
        line_count = sum(1 for line in file)
    print(f"Total lines: {line_count}")
except FileNotFoundError:
    print("File not found!")


#----- How do you check if a file exists?

# 1. Using os.path.exists() (Works for Files & Directories)

import os

if os.path.exists("example.txt"):
    print("File exists!")
else:
    print("File does not exist.")


# 2. Using os.path.isfile() (Files Only)

import os

if os.path.isfile("example.txt"):
    print("File exists!")
else:
    print("File does not exist.")

# 3. Using pathlib.Path.exists() (Modern Approach)

from pathlib import Path

file_path = Path("example.txt")

if file_path.exists():
    print("File exists!")
else:
    print("File does not exist.")


# 4. Using try-except (Prevents Errors)

try:
    with open("example.txt", "r"):
        print("File exists!")
except FileNotFoundError:
    print("File does not exist.")


#----- How do you delete a file using Python?


# 1. Using os.remove() (Traditional Approach)

import os

file_path = "example.txt"

if os.path.exists(file_path):  # Check if file exists
    os.remove(file_path)
    print("File deleted successfully!")
else:
    print("File does not exist.")


# 2. Using pathlib.Path.unlink() (Modern Approach)

from pathlib import Path

file = Path("example.txt")

if file.exists():  # Check if file exists
    file.unlink()
    print("File deleted successfully!")
else:
    print("File does not exist.")


# 3. Handling Errors with try-except

import os

try:
    os.remove("example.txt")
    print("File deleted successfully!")
except FileNotFoundError:
    print("File does not exist.")
except PermissionError:
    print("Permission denied! Cannot delete file.")


# 4. Deleting Multiple Files Using glob

import glob
import os

for file in glob.glob("*.txt"):  # Delete all `.txt` files in the directory
    os.remove(file)
    print(f"Deleted: {file}")


#----- How do you copy the contents of one file to another?

# 1. Using shutil.copyfile() (Recommended)

import shutil

shutil.copyfile("source.txt", "destination.txt")
print("File copied successfully!")


# 2. Using shutil.copy() (Copies Metadata Too)

import shutil

shutil.copy("source.txt", "destination.txt")
print("File copied successfully!")


# 3. Using shutil.copy2() (Copies Everything: Content + Metadata)

import shutil

shutil.copy2("source.txt", "destination.txt")
print("File copied successfully!")


# 4. Using Manual Read & Write (For Learning)

with open("source.txt", "r") as src, open("destination.txt", "w") as dest:
    dest.write(src.read())

print("File copied successfully!")


# 5. Copying Binary Files (Images, Videos, etc.)

with open("source.jpg", "rb") as src, open("destination.jpg", "wb") as dest:
    dest.write(src.read())

print("Binary file copied successfully!")

#----- How do you find and replace text in a file?

# 1. Basic Find and Replace (read() + write())

file_path = "example.txt"

with open(file_path, "r") as file:
    content = file.read()  # Read entire file

content = content.replace("old_text", "new_text")  # Replace text

with open(file_path, "w") as file:
    file.write(content)  # Write modified content back

print("Text replaced successfully!")


# 2. Find and Replace Line by Line (Efficient for Large Files)

file_path = "example.txt"
temp_file = "temp.txt"

with open(file_path, "r") as file, open(temp_file, "w") as temp:
    for line in file:
        temp.write(line.replace("old_text", "new_text"))  # Replace in each line

import os

os.replace(temp_file, file_path)  # Replace original file with modified file

print("Text replaced successfully!")


# 3. Find and Replace Using fileinput (In-Place Editing)

import fileinput

file_path = "example.txt"

for line in fileinput.input(file_path, inplace=True):
    print(line.replace("old_text", "new_text"), end="")

print("Text replaced successfully!")


# 4. Using Regular Expressions (re.sub())

import re

file_path = "example.txt"

with open(file_path, "r") as file:
    content = file.read()

content = re.sub(r"\bold_text\b", "new_text", content)  # Replace exact word

with open(file_path, "w") as file:
    file.write(content)

print("Text replaced successfully!")

#----- How do you read a file line by line?


# 1. Using a for Loop (Most Efficient)

with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # `.strip()` removes newline characters


# 2. Using readline() (Manual Line-by-Line Reading)

with open("example.txt", "r") as file:
    line = file.readline()
    while line:
        print(line.strip())
        line = file.readline()


# 3. Using readlines() (Stores Lines in a List)

with open("example.txt", "r") as file:
    lines = file.readlines()  # Reads all lines into a list

for line in lines:
    print(line.strip())


# 4. Using fileinput for Large Files

import fileinput

for line in fileinput.input("example.txt"):
    print(line.strip())

#----- How do you handle file errors using try-except?

# 1. Handling FileNotFoundError

try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: File not found!")


# 2. Handling PermissionError (File Cannot Be Accessed)

try:
    with open("/system/protected_file.txt", "r") as file:
        content = file.read()
except PermissionError:
    print("Error: You don't have permission to access this file!")


# 3. Handling Multiple File Errors

try:
    with open("example.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File does not exist!")
except PermissionError:
    print("Error: Permission denied!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")


# 4. Handling Errors While Writing to a File

try:
    with open("readonly.txt", "w") as file:
        file.write("This is a test.")
except IOError:
    print("Error: Unable to write to file!")


# 5. Using finally to Ensure File Closure

try:
    file = open("example.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("Error: File not found!")
finally:
    if "file" in locals() and not file.closed:
        file.close()
        print("File closed successfully.")

"""

# *****8. Object-Oriented Programming (OOP) Coding Questions
"""
#----- How do you create a class and an object in Python?


# 1. Creating a Simple Class and Object


class Car:
    def __init__(self, brand, model):  # Constructor
        self.brand = brand  # Attribute
        self.model = model  # Attribute

    def display_info(self):  # Method
        print(f"Car: {self.brand} {self.model}")


# Creating an object (instance of the class)
my_car = Car("Toyota", "Camry")

# Accessing attributes and methods
print(my_car.brand)  # Output: Toyota
print(my_car.model)  # Output: Camry
my_car.display_info()  # Output: Car: Toyota Camry


# 2. Creating Multiple Objects

car1 = Car("Honda", "Civic")
car2 = Car("Ford", "Mustang")

car1.display_info()  # Output: Car: Honda Civic
car2.display_info()  # Output: Car: Ford Mustang

# 3. Adding a Method to Modify Attributes


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def update_model(self, new_model):
        self.model = new_model


car = Car("Tesla", "Model 3")
print(car.model)  # Output: Model 3

car.update_model("Model S")
print(car.model)  # Output: Model S


# 4. Using Class and Instance Variables


class Car:
    wheels = 4  # Class variable (shared by all instances)

    def __init__(self, brand, model):
        self.brand = brand  # Instance variable
        self.model = model  # Instance variable


car1 = Car("BMW", "X5")
car2 = Car("Audi", "Q7")

print(car1.wheels)  # Output: 4
print(car2.wheels)  # Output: 4
# ✅ Class variables (shared by all objects) vs. instance variables (unique per object).

#----- How do you define a constructor (__init__ method) in a class?


# 1. Basic Constructor Example


class Person:
    def __init__(self, name, age):  # Constructor
        self.name = name  # Instance variable
        self.age = age  # Instance variable

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Creating an object (constructor is automatically called)
person1 = Person("Alice", 25)
person1.display_info()  # Output: Name: Alice, Age: 25


# 2. Constructor with Default Values


class Person:
    def __init__(self, name="Unknown", age=0):  # Default values
        self.name = name
        self.age = age


person1 = Person()  # Uses default values
person2 = Person("Bob", 30)

print(person1.name, person1.age)  # Output: Unknown 0
print(person2.name, person2.age)  # Output: Bob 30

# 3. Constructor with Private Attributes (__attribute)


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance  # Private variable (cannot be accessed directly)

    def get_balance(self):
        return self.__balance  # Access private variable via method


account = BankAccount("Alice", 1000)
print(account.get_balance())  # Output: 1000
# print(account.__balance)  # Error: AttributeError

#----- How do you implement inheritance in Python?

# 1. Single Inheritance (Basic Example)


# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I make a sound"


# Child class (inherits from Animal)
class Dog(Animal):
    def speak(self):
        return "Woof! Woof!"


# Creating an object of the child class
dog = Dog("Buddy")
print(dog.name)  # Output: Buddy (inherited from Animal)
print(dog.speak())  # Output: Woof! Woof! (overridden method)


# 2. Calling Parent Class Methods Using super()
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I make a sound"


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent constructor
        self.breed = breed

    def speak(self):
        return super().speak() + " but I also bark!"


dog = Dog("Max", "Golden Retriever")
print(dog.name)  # Output: Max
print(dog.breed)  # Output: Golden Retriever
print(dog.speak())  # Output: I make a sound but I also bark!


# 3. Multiple Inheritance (Inheriting from Multiple Classes)
class Animal:
    def eat(self):
        return "I can eat"


class Walker:
    def walk(self):
        return "I can walk"


class Dog(Animal, Walker):
    def bark(self):
        return "Woof!"


dog = Dog()
print(dog.eat())  # Output: I can eat (from Animal)
print(dog.walk())  # Output: I can walk (from Walker)
print(dog.bark())  # Output: Woof! (from Dog)

# 4. Multilevel Inheritance (Child → Parent → Grandparent)


class Animal:
    def speak(self):
        return "I make a sound"


class Mammal(Animal):
    def has_fur(self):
        return True


class Dog(Mammal):
    def speak(self):
        return "Woof!"


dog = Dog()
print(dog.speak())  # Output: Woof! (Overridden in Dog)
print(dog.has_fur())  # Output: True (Inherited from Mammal)


#----- How do you override a method in Python?

 # 1. Basic Method Overriding


class Animal:
    def speak(self):
        return "I make a sound"


class Dog(Animal):
    def speak(self):  # Overriding the parent method
        return "Woof! Woof!"


# Creating objects
animal = Animal()
dog = Dog()

print(animal.speak())  # Output: I make a sound (Parent method)
print(dog.speak())  # Output: Woof! Woof! (Overridden method)


# 2. Using super() to Call Parent Method


class Animal:
    def speak(self):
        return "I make a sound"


class Dog(Animal):
    def speak(self):
        return super().speak() + " but I also bark!"  # Call parent method


dog = Dog()
print(dog.speak())  # Output: I make a sound but I also bark!


# 3. Overriding the Constructor (__init__)


class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent constructor
        self.breed = breed


dog = Dog("Buddy", "Golden Retriever")
print(dog.name)  # Output: Buddy
print(dog.breed)  # Output: Golden Retriever


# 4. Overriding With Multiple Inheritance


class Animal:
    def speak(self):
        return "Animal sound"


class Walker:
    def speak(self):
        return "I can walk"


class Dog(Animal, Walker):  # Inherits from both
    def speak(self):
        return "Woof! Woof!"


dog = Dog()
print(dog.speak())  # Output: Woof! Woof! (Overrides both parent methods)


#----- How do you define a class method and a static method?


# 1. Class Method (@classmethod)
# 🔹 Uses cls to modify class-level attributes.
# 🔹 Can be called on a class or an instance.


class Car:
    brand = "Toyota"  # Class attribute

    @classmethod
    def set_brand(cls, new_brand):  # Uses `cls` instead of `self`
        cls.brand = new_brand


# Calling the class method
Car.set_brand("Honda")
print(Car.brand)  # Output: Honda

# Works on an instance too
car1 = Car()
car1.set_brand("Ford")
print(Car.brand)  # Output: Ford


# 2. Static Method (@staticmethod)
# 🔹 Does NOT modify class or instance attributes (no self or cls).
# 🔹 Used for utility/helper functions related to the class.


class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b


# Calling the static method
print(MathUtils.add(5, 3))  # Output: 8

# Works with an instance too
math_obj = MathUtils()
print(math_obj.add(10, 2))  # Output: 12


# 3. Difference Between @classmethod and @staticmethod
# Feature	@classmethod	@staticmethod
# Takes cls as first argument?	✅ Yes	❌ No
# Can modify class attributes?	✅ Yes	❌ No
# Can be called on an instance?	✅ Yes	✅ Yes
# Can access instance (self) attributes?	❌ No	❌ No
# Best for?	Modifying class variables	Utility functions


#----- How do you implement multiple inheritance?

# 1. Basic Multiple Inheritance Example


class Animal:
    def speak(self):
        return "I make a sound"


class Walker:
    def walk(self):
        return "I can walk"


# Dog inherits from BOTH Animal and Walker
class Dog(Animal, Walker):
    def bark(self):
        return "Woof! Woof!"


dog = Dog()
print(dog.speak())  # Output: I make a sound (from Animal)
print(dog.walk())  # Output: I can walk (from Walker)
print(dog.bark())  # Output: Woof! Woof! (from Dog)


# 2. Method Resolution Order (MRO) in Multiple Inheritance
# 🔹 MRO (Method Resolution Order) determines the order in which Python looks for methods in classes.


class A:
    def show(self):
        return "Class A"


class B(A):
    def show(self):
        return "Class B"


class C(A):
    def show(self):
        return "Class C"


class D(B, C):  # Inherits from B and C
    pass


d = D()
print(d.show())  # Output: Class B
print(D.mro())  # Show method resolution order


# 3. Using super() in Multiple Inheritance


class A:
    def show(self):
        return "Class A"


class B(A):
    def show(self):
        return super().show() + " -> Class B"


class C(A):
    def show(self):
        return super().show() + " -> Class C"


class D(B, C):
    def show(self):
        return super().show() + " -> Class D"


d = D()
print(d.show())  # Output: Class A -> Class C -> Class B -> Class D

#----- How do you create private and protected variables?


# 1. Public, Protected, and Private Variables
# Type	Naming Convention	Accessible Where?
# Public	self.var	Anywhere (inside & outside the class)
# Protected	_self.var (Single _)	Inside the class and subclasses (convention, not enforced)
# Private	__self.var (Double __)	Only inside the class (name-mangled)


# 2. Public Variable (Accessible Everywhere)


class Car:
    def __init__(self, brand):
        self.brand = brand  # Public variable


car = Car("Toyota")
print(car.brand)  # Output: Toyota (Accessible outside class)


# 3. Protected Variable (Convention: Single Underscore _var)


class Car:
    def __init__(self, brand, model):
        self.brand = brand  # Public
        self._model = model  # Protected (Convention: Don't access outside)


class ElectricCar(Car):
    def display(self):
        return f"Car Model: {self._model}"  # Accessible in subclass


car = ElectricCar("Tesla", "Model S")
print(car._model)  # ⚠ Technically accessible, but should not be used


# 4. Private Variable (Double Underscore __var)


class Car:
    def __init__(self, brand, price):
        self.brand = brand  # Public
        self.__price = price  # Private (cannot be accessed outside)

    def get_price(self):
        return self.__price  # Access private variable inside class


car = Car("BMW", 50000)
print(car.brand)  # Output: BMW
print(car.get_price())  # Output: 50000
# print(car.__price)  # ❌ AttributeError: 'Car' object has no attribute '__price'


# 5. Private Setter and Getter Methods


class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.__price = price

    def get_price(self):  # Getter method
        return self.__price

    def set_price(self, new_price):  # Setter method
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid price!")


car = Car("Audi", 60000)
print(car.get_price())  # Output: 60000

car.set_price(65000)  # Updating private attribute
print(car.get_price())  # Output: 65000



#----- How do you use the super() function?


# 1. Using super() to Call Parent Constructor


class Parent:
    def __init__(self, name):
        self.name = name
        print(f"Parent Constructor: {self.name}")


class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Calls Parent's constructor
        self.age = age
        print(f"Child Constructor: {self.age}")


child = Child("Alice", 25)
# 🔹 Output:

# Parent Constructor: Alice
# Child Constructor: 25


# 2. Using super() to Call Parent Method


class Parent:
    def greet(self):
        return "Hello from Parent"


class Child(Parent):
    def greet(self):
        return super().greet() + " and Hello from Child"


child = Child()
print(child.greet())  # Output: Hello from Parent and Hello from Child


# 3. Using super() in Multiple Inheritance (MRO)


class A:
    def show(self):
        return "Class A"


class B(A):
    def show(self):
        return super().show() + " -> Class B"


class C(A):
    def show(self):
        return super().show() + " -> Class C"


class D(B, C):  # Inherits from both B and C
    def show(self):
        return super().show() + " -> Class D"


d = D()
print(d.show())

# 🔹 Output (MRO Resolution):
# Class A -> Class C -> Class B -> Class D


# 4. Using super() for __str__ Overriding


class Person:
    def __str__(self):
        return "Person class"


class Student(Person):
    def __str__(self):
        return super().__str__() + " -> Student class"


s = Student()
print(s)  # Output: Person class -> Student class


#----- How do you implement operator overloading?


# 1. Overloading the + Operator (__add__)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):  # Overloading +
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):  # For printing objects
        return f"({self.x}, {self.y})"


p1 = Point(2, 3)
p2 = Point(4, 5)

p3 = p1 + p2  # Calls __add__()
print(p3)  # Output: (6, 8)
# ✅ Best for: Adding objects of a class.


# 2. Overloading the - Operator (__sub__)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __sub__(self, other):  # Overloading -
        return Point(self.x - other.x, self.y - other.y)


p1 = Point(10, 8)
p2 = Point(4, 5)

p3 = p1 - p2  # Calls __sub__()
print(p3)  # Output: (6, 3)


# 3. Overloading the * Operator (__mul__)


class Product:
    def __init__(self, price):
        self.price = price

    def __mul__(self, quantity):
        return self.price * quantity  # Multiply price by quantity


item = Product(10)
total_cost = item * 5  # Calls __mul__()
print(total_cost)  # Output: 50


# 4. Overloading Comparison Operators (==, <, >)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __eq__(self, other):  # Overloading ==
        return self.marks == other.marks

    def __lt__(self, other):  # Overloading <
        return self.marks < other.marks


s1 = Student("Alice", 90)
s2 = Student("Bob", 85)

print(s1 == s2)  # Output: False
print(s1 < s2)  # Output: False


# 5. Overloading str() (__str__)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):  # Overloading str()
        return f"Person(Name: {self.name}, Age: {self.age})"


p = Person("John", 30)
print(p)  # Output: Person(Name: John, Age: 30)
    
#----- How do you create a singleton class in Python?


# 1. Using a Class Attribute (Simplest Approach)


class Singleton:
    _instance = None  # Class-level attribute

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# Creating objects
obj1 = Singleton()
obj2 = Singleton()

print(obj1 is obj2)  # Output: True (Both objects are the same)


# 2. Using __new__() with Arguments


class Singleton:
    _instance = None

    def __new__(cls, value):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.value = value  # Store initial argument
        return cls._instance


obj1 = Singleton(10)
obj2 = Singleton(20)

print(obj1.value)  # Output: 10
print(obj2.value)  # Output: 10 (Value remains the same)
print(obj1 is obj2)  # Output: True

# 3. Using a Decorator (@singleton)


def singleton(cls):
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance


@singleton
class MyClass:
    def __init__(self, value):
        self.value = value


obj1 = MyClass(100)
obj2 = MyClass(200)

print(obj1.value)  # Output: 100
print(obj2.value)  # Output: 100
print(obj1 is obj2)  # Output: True


# 4. Using a Metaclass (SingletonMeta)


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Singleton(metaclass=SingletonMeta):
    def __init__(self, value):
        self.value = value


obj1 = Singleton(500)
obj2 = Singleton(1000)

print(obj1.value)  # Output: 500
print(obj2.value)  # Output: 500
print(obj1 is obj2)  # Output: True


"""

# *****9. Exception Handling Coding Questions
"""

#----- How do you handle exceptions using try-except?

try:
    # Code that might raise an exception
    num = int(input("Enter a number: "))
    result = 10 / num  # Might raise ZeroDivisionError
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter a number.")
except Exception as e:
    print(f"Unexpected error: {e}")
print("Code completed successfully...")
# This will always run irrespective of whether an exception occurred or not

# OP:
# Enter a number: 1.5+
# Error: Invalid input. Please enter a number.
# Code completed successfully...

# ---------------OR------------
file = None
try:
    # file = None
    file = open("example.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Error: File not found.")
else:
    print("File read successfully!")
finally:
    if file is not None:
        file.close()
    print("File closed.")

# OP:
# Error: File not found.
# File closed.


#----- How do you handle multiple exceptions in a single block?


try:
    x = int("abc")  # This raises a ValueError
except (ValueError, TypeError) as e:
    print(f"An error occurred: {e}")


try:
    y = 10 / 0  # This raises a ZeroDivisionError
except ValueError:
    print("Value error occurred")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:  # Generic catch-all
    print(f"Some other error: {e}")


try:
    z = 1 / 0
except Exception as e:
    print(f"An unexpected error occurred: {e}")


# OP:
# An error occurred: invalid literal for int() with base 10: 'abc'
# Cannot divide by zero
# An unexpected error occurred: division by zero


#----- How do you raise a custom exception?


class CustomError(Exception):
    # A simple custom exception

    pass


# Raising the exception
raise CustomError("Something went wrong!")

# ---------OR---------------


class CustomError(Exception):
    def __init__(self, message, code):
        self.message = message
        self.code = code
        super().__init__(f"Error {code}: {message}")


# Raising the custom exception
try:
    raise CustomError("Invalid input", 400)
except CustomError as e:
    print(e)  # Output: Error 400: Invalid input


# ---------OR---------------


class NegativeNumberError(Exception):
    # Exception raised when a negative number is encountered

    def __init__(self, value):
        self.value = value
        super().__init__(f"Negative value not allowed: {value}")


def check_positive(number):
    if number < 0:
        raise NegativeNumberError(number)
    return number


# Testing
try:
    check_positive(-5)
except NegativeNumberError as e:
    print(e)  # Output: Negative value not allowed: -5



#----- How do you use the finally block?


try:
    # Code that may raise an exception
    x = 1 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("This will always execute.")
# OP:
# Cannot divide by zero!
# This will always execute.

# ----------OR-----------

try:
    file = open("example.txt", "w")
    file.write("Hello, World!")
    # Uncomment below line to see how finally executes even with an exception
    # x = 1 / 0
finally:
    file.close()  # Ensures the file is closed even if an error occurs
    print("File closed.")

# ----------OR-----------


class DatabaseConnection:
    def __init__(self):
        print("Database connection opened.")

    def close(self):
        print("Database connection closed.")


# Simulating database usage
try:
    db = DatabaseConnection()
    raise ValueError("Some database error")  # Simulating an error
except ValueError as e:
    print(f"Error: {e}")
finally:
    db.close()  # Ensures the connection is closed

# Database connection opened.
# Error: Some database error
# Database connection closed.


#----- How do you catch specific exception types?

try:
    x = 1 / 0  # Raises ZeroDivisionError
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Cannot divide by zero!
# ----------OR-----------

try:
    y = int("abc")  # Raises ValueError
except (ValueError, TypeError) as e:
    print(f"Error occurred: {e}")
# Error occurred: invalid literal for int() with base 10: 'abc'

# ----------OR-----------

try:
    x = 1 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid value!")
except Exception as e:  # Generic catch-all for unexpected errors
    print(f"An unexpected error occurred: {e}")
# Cannot divide by zero!

# ----------OR-----------

try:
    my_list = [1, 2, 3]
    print(my_list[5])  # Raises IndexError
except IndexError as e:
    print(f"Index error: {e}")

# Index error: list index out of range

# ----------OR-----------

try:
    f = open("example.txt", "r")  # Raises FileNotFoundError if missing
except FileNotFoundError:
    print("File not found!")
finally:
    print("Execution completed.")

# File not found!
# Execution completed.

# ----------OR-----------


class CustomError(Exception): #Custom exception for demonstration
    pass

try:
    raise CustomError("This is a custom exception")
except CustomError as e:
    print(f"Caught a custom error: {e}")

# Caught a custom error: This is a custom exception


#----- How do you log exceptions in a file?


import logging

# Configure logging to a file
logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

try:
    x = 1 / 0  # This raises ZeroDivisionError
except ZeroDivisionError as e:
    logging.error("An error occurred: %s", e)


# 2025-03-27 12:34:56,789 - ERROR - An error occurred: division by zero

# --------------OR----------------

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

try:
    y = int("abc")  # Raises ValueError
except ValueError:
    logging.exception("Exception occurred")

# Example content of error.log:
# 2025-03-27 12:35:10,567 - ERROR - Exception occurred
# Traceback (most recent call last):
#   File "script.py", line 6, in <module>
#     y = int("abc")
# ValueError: invalid literal for int() with base 10: 'abc'

# --------------OR----------------

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

try:
    z = [1, 2, 3]
    print(z[5])  # Raises IndexError
except (IndexError, KeyError) as e:
    logging.error("Specific error occurred: %s", e)
except Exception as e:
    logging.error("Unexpected error: %s", e)

# --------------OR----------------

import logging

# Create and configure logger
logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("error.log"),  # Save logs to a file
        logging.StreamHandler(),  # Print logs to console
    ],
)

try:
    x = 1 / 0
except ZeroDivisionError:
    logging.exception("A division error occurred!")


#----- How do you implement assertions in Python?

assert condition, "Optional error message"
# If condition is True, nothing happens.
# If condition is False, an AssertionError is raised.

# --------------OR--------------

x = 10
assert x > 0  # Passes, no error
assert x < 0, "x should be negative"  # Fails, raises AssertionError

# Traceback (most recent call last):
#   File "script.py", line 3, in <module>
#     assert x < 0, "x should be negative"
# AssertionError: x should be negative

# --------------OR--------------


def divide(a, b):
    assert b != 0, "Denominator cannot be zero"
    return a / b


print(divide(10, 2))  # Works fine
print(divide(5, 0))  # Raises AssertionError
# AssertionError: Denominator cannot be zero

# --------------OR--------------


def greet(name: str):
    assert isinstance(name, str), "Name must be a string"
    print(f"Hello, {name}!")


greet("Alice")  # Works fine
greet(123)  # Raises AssertionError

# python -O script.py  # Disables assertions


#----- How do you create a custom exception class?


class CustomError(Exception):
    # A custom exception class.

    def __init__(self, message):
        super().__init__(message)  # Call the base class constructor


# Raising the custom exception
try:
    raise CustomError("This is a custom exception")
except CustomError as e:
    print(f"Caught an exception: {e}")

# --------------OR---------------


class CustomError(Exception):
    # A custom exception with extra attributes.

    def __init__(self, message, code):
        super().__init__(message)
        self.code = code  # Custom attribute


try:
    raise CustomError("An error occurred", 404)
except CustomError as e:
    print(f"Error: {e}, Code: {e.code}")


#----- How do you use else with exception handling?


try:
    # Code that might raise an exception
    result = 10 / 2  # No exception
except ZeroDivisionError as e:
    print(f"Error: {e}")
else:
    # This runs only if no exceptions occur
    print(f"Success! The result is {result}")

# --------------OR---------------

try:
    num = int(input("Enter a number: "))
    result = 100 / num
except ValueError:
    print("Please enter a valid integer.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(f"Result: {result}")  # Runs only if no exception occurs


#----- How do you suppress exceptions using contextlib.suppress()?


from contextlib import suppress

# Trying to remove a file that may not exist
import os

with suppress(FileNotFoundError):
    os.remove("non_existent_file.txt")
print("No error raised, program continues execution.")

"""

# ***** 10. Advanced Python Coding Questions
"""

#----- How do you generate a random number in Python?


import random

num = random.randint(1, 10)  # Random integer between 1 and 10 (inclusive)
print(num)

num = random.random()  # Random float between 0.0 and 1.0
print(num)

num = random.gauss(0, 1)  # Mean=0, Standard Deviation=1
print(num)

num = random.randrange(1, 10, 2)  # Random odd number between 1 and 9
print(num)

import secrets

num = secrets.randbelow(100)  # Random integer between 0 and 99
print(num)


#----- How do you shuffle a list randomly?

import random

my_list = [1, 2, 3, 4, 5]
random.shuffle(my_list)
print(my_list)  # Output will be a random order of [1, 2, 3, 4, 5]

# --------------OR---------------

shuffled_list = random.sample(my_list, len(my_list))
print(shuffled_list)  # Random order
print(my_list)  # Original list remains unchanged


#----- How do you measure the execution time of a program?

from datetime import datetime

start_time = datetime.now()

# Code to measure
for i in range(1000000):
    pass

end_time = datetime.now()
execution_time = end_time - start_time
print(f"Execution time: {execution_time.total_seconds()} seconds")


#----- How do you work with date and time in Python?


from datetime import datetime
now = datetime.now()
print(now)  # Example: 2025-03-27 14:30:15.123456


formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(formatted)  # Example: 2025-03-27 14:30:15


date_str = "2025-03-27 14:30:15"
date_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(date_obj)


from datetime import date
today = date.today()
print(today)  # Example: 2025-03-27


from datetime import timedelta
tomorrow = now + timedelta(days=1)
print(tomorrow)  # Next day's date

one_week_later = now + timedelta(weeks=1)
print(one_week_later)


timestamp = now.timestamp()
print(timestamp)  # Example: 1740775815.123456


dt_from_timestamp = datetime.fromtimestamp(timestamp)
print(dt_from_timestamp)


    
#----- How do you implement multithreading in Python?

import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(1)  # Simulate some work

# Create a thread
thread = threading.Thread(target=print_numbers)

# Start the thread
thread.start()

# Main program continues running
print("Main program is running...")

# Wait for thread to finish
thread.join()
print("Thread finished!")



#----- How do you create a generator function?

def my_generator():
    yield 1
    yield 2
    yield 3

# Using the generator
gen = my_generator()

print(next(gen))  # Output: 1
print(next(gen))  # Output: 2
print(next(gen))  # Output: 3
# print(next(gen))  # This will raise StopIteration


#----- How do you serialize and deserialize data using pickle?

import pickle

data = {"name": "Alice", "age": 25, "city": "New York"}

# Save to a file
with open("data.pkl", "wb") as file:
    pickle.dump(data, file)

print("Data serialized and saved!")


# Load from the file
with open("data.pkl", "rb") as file:
    loaded_data = pickle.load(file)

print("Deserialized Data:", loaded_data)


#----- How do you make an HTTP request in Python using requests?

pip install requests
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# Check status code
if response.status_code == 200:
    print(response.json())  # Convert JSON response to Python dict
else:
    print("Request failed:", response.status_code)


params = {"userId": 1}
response = requests.get("https://jsonplaceholder.typicode.com/posts", params=params)

print(response.url)  # See the final URL with parameters
print(response.json())  # Parsed JSON response


data = {"title": "New Post", "body": "This is a test post", "userId": 1}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)

print(response.status_code)  # Expected: 201 (Created)
print(response.json())  # Response data


form_data = {"username": "testuser", "password": "securepassword"}

response = requests.post("https://httpbin.org/post", data=form_data)

print(response.json())  # See the echoed response


headers = {"Authorization": "Bearer YOUR_ACCESS_TOKEN"}

response = requests.get("https://jsonplaceholder.typicode.com/posts", headers=headers)
print(response.status_code)


try:
    response = requests.get("https://jsonplaceholder.typicode.com/invalid-url")
    response.raise_for_status()  # Raises an error for 4xx or 5xx status codes
except requests.exceptions.RequestException as e:
    print("Error:", e)


response = requests.get("https://via.placeholder.com/150", stream=True)

with open("image.png", "wb") as file:
    for chunk in response.iter_content(1024):  # Read in 1KB chunks
        file.write(chunk)

print("Image downloaded successfully!")


#----- How do you implement caching in Python? 

from functools import lru_cache

@lru_cache(maxsize=100)  # Cache up to 100 results
def slow_function(x):
    print(f"Computing for {x}...")
    return x * x  # Example: Expensive computation

print(slow_function(5))  # Computes and stores in cache
print(slow_function(5))  # Returns cached result instantly


pip install cachetools
from cachetools import TTLCache

cache = TTLCache(maxsize=100, ttl=10)  # Store up to 100 items, expire after 10 seconds

cache["key"] = "value"

import time
time.sleep(11)  # Wait 11 seconds
print(cache.get("key"))  # None (expired)


pip install diskcache
from diskcache import Cache

cache = Cache("./cache_dir")  # Stores cache in a folder

cache.set("username", "Alice", expire=60)  # Expires in 60 seconds

print(cache.get("username"))  # Output: Alice


pip install requests-cache
import requests
import requests_cache

requests_cache.install_cache("api_cache", expire_after=300)  # Cache expires in 5 minutes

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.json())

# ----- How do you connect to a database using Python?
 
# 1. SQLite (Built-in)
# SQLite is included in Python's standard library, so you don't need to install anything extra.
import sqlite3

# Connect to database (or create if it doesn't exist)
conn = sqlite3.connect("my_database.db")

# Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Example: Create a table
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")

# Commit and close connection
conn.commit()
conn.close()


# 2. MySQL (Using mysql-connector-python)
# You'll need to install the MySQL connector:

# pip install mysql-connector-python
# Then, connect using:

# import mysql.connector
# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="your_password",
    database="your_database",
)

cursor = conn.cursor()

# Example: Fetch data
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)

# Close the connection
conn.close()


# 3. PostgreSQL (Using psycopg2)
# First, install psycopg2:

# pip install psycopg2
# import psycopg2
# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="your_database",
    user="your_username",
    password="your_password",
    host="localhost",
    port="5432",
)

cursor = conn.cursor()

# Example: Insert data
cursor.execute("INSERT INTO users (name) VALUES (%s)", ("Alice",))
conn.commit()

cursor.close()
conn.close()


# 4. MongoDB (NoSQL, Using pymongo)
# First, install pymongo:

# pip install pymongo
# from pymongo import MongoClient
# Connect to MongoDB

client = MongoClient("mongodb://localhost:27017/")
db = client["my_database"]
collection = db["users"]

# Example: Insert a document
collection.insert_one({"name": "Alice", "age": 25})

# Example: Find all users
for user in collection.find():
    print(user)

"""