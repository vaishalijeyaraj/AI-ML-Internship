# ============================================================
# PYTHON TUPLES - COMPLETE PRACTICE & LEARNING CODE
# ============================================================




# ------------------------------------------------------------
# 1. CREATING A TUPLE
# ------------------------------------------------------------

# Creating a tuple using parentheses
mytuple = ("apple", "banana", "cherry")
print(mytuple)
# Output: ('apple', 'banana', 'cherry')


# Creating a tuple without parentheses
mytuple = "apple", "banana", "cherry"
print(mytuple)
# Output: ('apple', 'banana', 'cherry')







# ------------------------------------------------------------
# 2. TUPLE ITEMS - ORDERED
# ------------------------------------------------------------

mytuple = ("apple", "banana", "cherry")

print(mytuple[0])  # Output: apple
print(mytuple[1])  # Output: banana
print(mytuple[2])  # Output: cherry






# ------------------------------------------------------------
# 3. TUPLES ALLOW DUPLICATE VALUES
# ------------------------------------------------------------

mytuple = ("apple", "banana", "cherry", "apple", "cherry")

print(mytuple)
# Output: ('apple', 'banana', 'cherry', 'apple', 'cherry')







# ------------------------------------------------------------
# 4. FIND TUPLE LENGTH - len()
# ------------------------------------------------------------

mytuple = ("apple", "banana", "cherry")

print(len(mytuple))
# Output: 3


# Duplicates are counted too
numbers = (10, 20, 10, 30, 10)

print(len(numbers))
# Output: 5






# ------------------------------------------------------------
# 5. CREATING A TUPLE WITH ONE ITEM
# ------------------------------------------------------------

# Correct way - comma is necessary
mytuple = ("apple",)

print(mytuple)
# Output: ('apple',)

print(type(mytuple))
# Output: <class 'tuple'>


# Not a tuple - it's a string
mytuple = ("apple")

print(mytuple)
# Output: apple

print(type(mytuple))
# Output: <class 'str'>







# ------------------------------------------------------------
# 6. CREATING AN EMPTY TUPLE
# ------------------------------------------------------------

mytuple = ()

print(mytuple)
# Output: ()

print(type(mytuple))
# Output: <class 'tuple'>

print(len(mytuple))
# Output: 0






# ------------------------------------------------------------
# 7. TUPLES WITH DIFFERENT DATA TYPES
# ------------------------------------------------------------

tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)

print(tuple1)
# Output: ('apple', 'banana', 'cherry')

print(tuple2)
# Output: (1, 5, 7, 9, 3)

print(tuple3)
# Output: (True, False, False)


# Mixing different data types in one tuple
student = ("Rahul", 21, 85.5, True)

print(student)
# Output: ('Rahul', 21, 85.5, True)






# ------------------------------------------------------------
# 8. CHECKING THE DATA TYPE - type()
# ------------------------------------------------------------

mytuple = ("apple", "banana", "cherry")

print(type(mytuple))
# Output: <class 'tuple'>






# ------------------------------------------------------------
# 9. USING THE tuple() CONSTRUCTOR
# ------------------------------------------------------------

mytuple = tuple(("apple", "banana", "cherry"))

print(mytuple)
# Output: ('apple', 'banana', 'cherry')


# Converting a list into a tuple
mylist = [10, 20, 30]

mytuple = tuple(mylist)

print(mytuple)
# Output: (10, 20, 30)


# Converting a string into a tuple
word = "Python"

mytuple = tuple(word)

print(mytuple)
# Output: ('P', 'y', 't', 'h', 'o', 'n')







# ------------------------------------------------------------
# 10. ACCESSING TUPLE ITEMS - POSITIVE INDEXING
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry", "orange")

print(fruits[0])
# Output: apple

print(fruits[1])
# Output: banana

print(fruits[2])
# Output: cherry

print(fruits[3])
# Output: orange


# ------------------------------------------------------------
# 11. NEGATIVE INDEXING
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry", "orange")

print(fruits[-1])
# Output: orange

print(fruits[-2])
# Output: cherry

print(fruits[-3])
# Output: banana

print(fruits[-4])
# Output: apple


# ------------------------------------------------------------
# 12. TUPLE SLICING
# ------------------------------------------------------------

numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])
# Output: (20, 30, 40)

print(numbers[:3])
# Output: (10, 20, 30)

print(numbers[2:])
# Output: (30, 40, 50, 60)

print(numbers[:])
# Output: (10, 20, 30, 40, 50, 60)


# ------------------------------------------------------------
# 13. SLICING WITH STEP
# ------------------------------------------------------------

numbers = (10, 20, 30, 40, 50, 60)

print(numbers[::2])
# Output: (10, 30, 50)

print(numbers[1::2])
# Output: (20, 40, 60)

print(numbers[::-1])
# Output: (60, 50, 40, 30, 20, 10)


# ------------------------------------------------------------
# 14. RANGE OF NEGATIVE INDEXES
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")

print(fruits[-4:-1])
# Output: ('orange', 'kiwi', 'melon')

print(fruits[-5:-2])
# Output: ('cherry', 'orange', 'kiwi', 'melon')


# ------------------------------------------------------------
# 15. CHECK IF AN ITEM EXISTS - in
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

if "apple" in fruits:
    print("Yes, apple is present")
# Output: Yes, apple is present


# Checking an item that doesn't exist
if "mango" in fruits:
    print("Mango exists")
else:
    print("Mango does not exist")
# Output: Mango does not exist


# ------------------------------------------------------------
# 16. CHECK IF AN ITEM DOES NOT EXIST - not in
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

if "mango" not in fruits:
    print("Mango is not present")
# Output: Mango is not present


# ------------------------------------------------------------
# 17. TUPLES ARE UNCHANGEABLE (IMMUTABLE)
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

# This will cause a TypeError because tuples cannot be changed
# fruits[1] = "orange"

# Error:
# TypeError: 'tuple' object does not support item assignment


# ------------------------------------------------------------
# 18. MODIFYING A TUPLE USING A LIST CONVERSION
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

# Convert tuple into list
temp = list(fruits)

# Modify an item
temp[1] = "orange"

# Add an item
temp.append("mango")

# Convert back into tuple
fruits = tuple(temp)

print(fruits)
# Output: ('apple', 'orange', 'cherry', 'mango')


# ------------------------------------------------------------
# 19. ADDING ITEMS TO A TUPLE USING CONCATENATION
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

fruits = fruits + ("mango",)

print(fruits)
# Output: ('apple', 'banana', 'cherry', 'mango')


# ------------------------------------------------------------
# 20. REMOVING ITEMS FROM A TUPLE USING LIST CONVERSION
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

temp = list(fruits)

temp.remove("banana")

fruits = tuple(temp)

print(fruits)
# Output: ('apple', 'cherry')


# ------------------------------------------------------------
# 21. TUPLE UNPACKING
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

a, b, c = fruits

print(a)
# Output: apple

print(b)
# Output: banana

print(c)
# Output: cherry


# ------------------------------------------------------------
# 22. UNPACKING USING ASTERISK (*)
# ------------------------------------------------------------

numbers = (10, 20, 30, 40, 50)

a, *b, c = numbers

print(a)
# Output: 10

print(b)
# Output: [20, 30, 40]

print(c)
# Output: 50


# ------------------------------------------------------------
# 23. LOOPING THROUGH A TUPLE - for LOOP
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

for fruit in fruits:
    print(fruit)

# Output:
# apple
# banana
# cherry


# ------------------------------------------------------------
# 24. LOOPING THROUGH A TUPLE - while LOOP
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

i = 0

while i < len(fruits):
    print(fruits[i])
    i += 1

# Output:
# apple
# banana
# cherry


# ------------------------------------------------------------
# 25. LOOPING USING enumerate()
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry")

for index, fruit in enumerate(fruits):
    print(index, fruit)

# Output:
# 0 apple
# 1 banana
# 2 cherry


# ------------------------------------------------------------
# 26. TUPLE METHOD - count()
# ------------------------------------------------------------

numbers = (10, 20, 10, 30, 10, 40)

print(numbers.count(10))
# Output: 3


# ------------------------------------------------------------
# 27. TUPLE METHOD - index()
# ------------------------------------------------------------

fruits = ("apple", "banana", "cherry", "banana")

print(fruits.index("banana"))
# Output: 1


# ------------------------------------------------------------
# 28. TUPLE CONCATENATION
# ------------------------------------------------------------

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

result = tuple1 + tuple2

print(result)
# Output: (1, 2, 3, 4, 5, 6)


# ------------------------------------------------------------
# 29. TUPLE REPETITION
# ------------------------------------------------------------

numbers = (1, 2, 3)

result = numbers * 3

print(result)
# Output: (1, 2, 3, 1, 2, 3, 1, 2, 3)


# ------------------------------------------------------------
# 30. MEMBERSHIP OPERATOR
# ------------------------------------------------------------

numbers = (1, 2, 3, 4, 5)

print(3 in numbers)
# Output: True

print(10 in numbers)
# Output: False

print(10 not in numbers)
# Output: True


# ------------------------------------------------------------
# 31. MINIMUM, MAXIMUM AND SUM
# ------------------------------------------------------------

numbers = (10, 20, 5, 30, 15)

print(min(numbers))
# Output: 5

print(max(numbers))
# Output: 30

print(sum(numbers))
# Output: 80


# ------------------------------------------------------------
# 32. SORTING A TUPLE
# ------------------------------------------------------------

numbers = (3, 1, 2, 5, 4)

result = sorted(numbers)

print(result)
# Output: [1, 2, 3, 4, 5]

print(type(result))
# Output: <class 'list'>


# ------------------------------------------------------------
# 33. PRACTICAL TUPLE EXAMPLES
# ------------------------------------------------------------

# RGB color values
color = (255, 0, 0)

print(color)
# Output: (255, 0, 0)


# Coordinates
location = (10.5, 20.3)

print(location)
# Output: (10.5, 20.3)


# Employee record
employee = (101, "Arun", "Developer")

print(employee)
# Output: (101, 'Arun', 'Developer')


# Days of the week
days = ("Monday", "Tuesday", "Wednesday", "Thursday",
         "Friday", "Saturday", "Sunday")

print(days)
# Output: ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')


# ------------------------------------------------------------
# 34. COMBINED ACCESS TUPLE PRACTICE
# ------------------------------------------------------------

languages = ("Python", "Java", "C++", "JavaScript", "Go")

# Positive indexing
print(languages[1])
# Output: Java

# Negative indexing
print(languages[-1])
# Output: Go

# Slicing
print(languages[1:4])
# Output: ('Java', 'C++', 'JavaScript')

# Beginning to a specified index
print(languages[:3])
# Output: ('Python', 'Java', 'C++')

# From a specified index to the end
print(languages[2:])
# Output: ('C++', 'JavaScript', 'Go')

# Negative slicing
print(languages[-4:-1])
# Output: ('Java', 'C++', 'JavaScript')

# Membership checking
print("Python" in languages)
# Output: True

print("Ruby" not in languages)
# Output: True


# ------------------------------------------------------------
# 35. PREDICT THE OUTPUT
# ------------------------------------------------------------

numbers = (5, 10, 15, 20, 25, 30, 35)

print(numbers[1:5])
# Output: (10, 15, 20, 25)

print(numbers[-5:-2])
# Output: (15, 20, 25)

print(numbers[:3])
# Output: (5, 10, 15)

print(numbers[-2:])
# Output: (30, 35)

print(20 in numbers)
# Output: True

print(100 not in numbers)
# Output: True


# ============================================================
# END OF PYTHON TUPLE PRACTICE
# ============================================================