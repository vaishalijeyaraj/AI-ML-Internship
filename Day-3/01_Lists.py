# ==========================================
# PYTHON LISTS - JOIN LISTS
# ==========================================

# 1. JOIN TWO LISTS USING + OPERATOR
# + combines two lists and creates a new list.
# The original lists remain unchanged.

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2

print(list3)
print(list1)
print(list2)

# Output:
# ['a', 'b', 'c', 1, 2, 3]
# ['a', 'b', 'c']
# [1, 2, 3]


# ==========================================
# 2. JOIN LISTS USING FOR LOOP AND APPEND()
# ==========================================
# The loop takes each item from list2 one at a time.
# append() adds each item to the end of list1.
# list1 is modified.

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

for x in list2:
    list1.append(x)

print(list1)
print(list2)

# Output:
# ['a', 'b', 'c', 1, 2, 3]
# [1, 2, 3]


# ==========================================
# 3. JOIN LISTS USING EXTEND()
# ==========================================
# extend() adds each element from list2 into list1.
# It modifies list1 directly.
# list2 remains unchanged.

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list1.extend(list2)

print(list1)
print(list2)

# Output:
# ['a', 'b', 'c', 1, 2, 3]
# [1, 2, 3]


# ==========================================
# 4. APPEND() VS EXTEND()
# ==========================================
# append() adds the entire list as ONE item.
# This creates a nested list.

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list1.append(list2)

print(list1)

# Output:
# ['a', 'b', 'c', [1, 2, 3]]


# extend() adds the items individually.
# It does not create a nested list.

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list1.extend(list2)

print(list1)

# Output:
# ['a', 'b', 'c', 1, 2, 3]


# ==========================================
# 5. EXTEND WITH A TUPLE
# ==========================================
# extend() accepts tuples too.
# The tuple elements are added individually.

fruits = ["apple", "banana"]
more_fruits = ("cherry", "orange")

fruits.extend(more_fruits)

print(fruits)

# Output:
# ['apple', 'banana', 'cherry', 'orange']


# ==========================================
# 6. EXTEND WITH A STRING
# ==========================================
# Strings are iterable.
# extend() adds each character individually.

letters = ["a", "b", "c"]

letters.extend("xyz")

print(letters)

# Output:
# ['a', 'b', 'c', 'x', 'y', 'z']


# ==========================================
# 7. EXTEND WITH A DICTIONARY
# ==========================================
# By default, extending with a dictionary adds its KEYS.

fruits = ["apple", "banana"]

mydict = {
    "fruit1": "cherry",
    "fruit2": "orange"
}

fruits.extend(mydict)

print(fruits)

# Output:
# ['apple', 'banana', 'fruit1', 'fruit2']


# ==========================================
# 8. EXTEND WITH DICTIONARY VALUES
# ==========================================
# .values() returns the dictionary's values.
# extend() adds those values to the list.

fruits = ["apple", "banana"]

mydict = {
    "fruit1": "cherry",
    "fruit2": "orange"
}

fruits.extend(mydict.values())

print(fruits)

# Output:
# ['apple', 'banana', 'cherry', 'orange']


# ==========================================
# 9. JOIN THREE LISTS USING +
# ==========================================
# + combines multiple lists into a new list.
# None of the original lists are modified.

list1 = [1, 2]
list2 = [3, 4]
list3 = [5, 6]

combined = list1 + list2 + list3

print(combined)
print(list1)
print(list2)
print(list3)

# Output:
# [1, 2, 3, 4, 5, 6]
# [1, 2]
# [3, 4]
# [5, 6]


# ==========================================
# 10. JOIN THREE LISTS USING EXTEND()
# ==========================================
# extend() modifies list1 each time it is called.
# list2 and list3 are added to list1 one after another.

list1 = [1, 2]
list2 = [3, 4]
list3 = [5, 6]

list1.extend(list2)
list1.extend(list3)

print(list1)

# Output:
# [1, 2, 3, 4, 5, 6]


# ==========================================
# 11. JOIN, THEN SORT
# ==========================================
# First, combine the lists using +.
# Then, sort the new list in ascending order.
# The original lists remain unchanged.

even_numbers = [2, 4, 6, 8]
odd_numbers = [1, 3, 5, 7]

combined = even_numbers + odd_numbers

print(combined)

combined.sort()

print(combined)
print(even_numbers)
print(odd_numbers)

# Output:
# [2, 4, 6, 8, 1, 3, 5, 7]
# [1, 2, 3, 4, 5, 6, 7, 8]
# [2, 4, 6, 8]
# [1, 3, 5, 7]