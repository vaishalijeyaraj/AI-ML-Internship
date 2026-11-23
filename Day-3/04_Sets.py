# 1. Access Set Items Using a For Loop

thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)

# Output (order may vary):
# apple
# banana
# cherry


# 2. Check if an Item Exists Using "in"

thisset = {"apple", "banana", "cherry"}

print("banana" in thisset)

# Output:
# True


# 3. Check if an Item Does Not Exist Using "in"

thisset = {"apple", "banana", "cherry"}

print("mango" in thisset)

# Output:
# False


# 4. Check if an Item Does Not Exist Using "not in"

thisset = {"apple", "banana", "cherry"}

print("banana" not in thisset)

# Output:
# False


# 5. Check if a Missing Item Using "not in"

thisset = {"apple", "banana", "cherry"}

print("mango" not in thisset)

# Output:
# True


# 6. Check Item Using "in" with an If Condition

thisset = {"apple", "banana", "cherry"}

if "banana" in thisset:
    print("Banana is available")

# Output:
# Banana is available


# 7. Check Item Using "not in" with an If Condition

thisset = {"apple", "banana", "cherry"}

if "mango" not in thisset:
    print("Mango is not available")

# Output:
# Mango is not available


# 8. Changing Set Items (Not Allowed Directly)

thisset = {"apple", "banana", "cherry"}

# thisset[0] = "orange"  # TypeError: Sets do not support indexing or assignment

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}


# 9. Replace an Item by Removing and Adding

thisset = {"apple", "banana", "cherry"}

thisset.remove("banana")
thisset.add("orange")

print(thisset)

# Output (order may vary):
# {'apple', 'orange', 'cherry'}










# 1. Add a Single Item Using add()

thisset = {"apple", "banana", "cherry"}

thisset.add("orange")

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry', 'orange'}


# 2. Add Items from Another Set Using update()

thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry', 'pineapple', 'mango', 'papaya'}


# 3. Add Items from a List Using update()

thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry', 'kiwi', 'orange'}


# 4. Add Items from a Tuple Using update()

thisset = {"apple", "banana", "cherry"}
mytuple = ("mango", "pineapple")

thisset.update(mytuple)

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry', 'mango', 'pineapple'}










# 1. remove() - Remove a Specific Item

thisset = {"apple", "banana", "cherry"}

thisset.remove("banana")

print(thisset)

# Output (order may vary):
# {'apple', 'cherry'}


# 2. remove() - Removing a Non-Existing Item (Error)

thisset = {"apple", "banana", "cherry"}

# thisset.remove("mango")  # KeyError: 'mango'


# 3. discard() - Remove a Specific Item

thisset = {"apple", "banana", "cherry"}

thisset.discard("banana")

print(thisset)

# Output (order may vary):
# {'apple', 'cherry'}


# 4. discard() - Removing a Non-Existing Item (No Error)

thisset = {"apple", "banana", "cherry"}

thisset.discard("mango")

print(thisset)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}


# 5. pop() - Remove an Arbitrary Item

thisset = {"apple", "banana", "cherry"}

x = thisset.pop()

print(x)
print(thisset)

# Possible Output (order may vary):
# apple
# {'banana', 'cherry'}


# 6. clear() - Remove All Items from the Set

thisset = {"apple", "banana", "cherry"}

thisset.clear()

print(thisset)

# Output:
# set()


# 7. del - Delete the Set Completely

thisset = {"apple", "banana", "cherry"}

del thisset

# print(thisset)  # NameError: name 'thisset' is not defined






# 1. Loop Through a Set Using a For Loop

thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)

# Possible Output (order may vary):
# apple
# banana
# cherry










# ==================================================
# 1. UNION - union()
# Combine two sets into a new set
# ==================================================

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3}


# ==================================================
# 2. UNION - Using | Operator
# ==================================================

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1 | set2
print(set3)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3}


# ==================================================
# 3. UNION - Joining Multiple Sets Using union()
# ==================================================

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

myset = set1.union(set2, set3, set4)
print(myset)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3, 'John', 'Elena',
#  'apple', 'bananas', 'cherry'}


# ==================================================
# 4. UNION - Joining Multiple Sets Using | Operator
# ==================================================

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

myset = set1 | set2 | set3 | set4
print(myset)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3, 'John', 'Elena',
#  'apple', 'bananas', 'cherry'}


# ==================================================
# 5. UNION - Joining a Set and a Tuple
# ==================================================

x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3}


# ==================================================
# 6. UPDATE - Add Items from Another Set
# Modifies the original set
# ==================================================

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set1.update(set2)
print(set1)

# Output (order may vary):
# {'a', 'b', 'c', 1, 2, 3}


# ==================================================
# 7. INTERSECTION - intersection()
# Keep only common items
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.intersection(set2)
print(set3)

# Output:
# {'apple'}


# ==================================================
# 8. INTERSECTION - Using & Operator
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 & set2
print(set3)

# Output:
# {'apple'}


# ==================================================
# 9. INTERSECTION_UPDATE - Modify the Original Set
# Keep only common items
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)
print(set1)

# Output:
# {'apple'}


# ==================================================
# 10. INTERSECTION - True, False, 1 and 0
# ==================================================

set1 = {"apple", 1, "banana", 0, "cherry"}
set2 = {False, "google", 1, "apple", 2, True}

set3 = set1.intersection(set2)
print(set3)

# Output (order may vary):
# {0, 1, 'apple'}


# ==================================================
# 11. DIFFERENCE - difference()
# Items in set1 but not in set2
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.difference(set2)
print(set3)

# Output (order may vary):
# {'banana', 'cherry'}


# ==================================================
# 12. DIFFERENCE - Using - Operator
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 - set2
print(set3)

# Output (order may vary):
# {'banana', 'cherry'}


# ==================================================
# 13. DIFFERENCE_UPDATE - Modify the Original Set
# Keep items from set1 that are not in set2
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.difference_update(set2)
print(set1)

# Output (order may vary):
# {'banana', 'cherry'}


# ==================================================
# 14. SYMMETRIC DIFFERENCE - symmetric_difference()
# Keep all non-common items from both sets
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2)
print(set3)

# Output (order may vary):
# {'banana', 'cherry', 'google', 'microsoft'}


# ==================================================
# 15. SYMMETRIC DIFFERENCE - Using ^ Operator
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 ^ set2
print(set3)

# Output (order may vary):
# {'banana', 'cherry', 'google', 'microsoft'}


# ==================================================
# 16. SYMMETRIC_DIFFERENCE_UPDATE - Modify Original Set
# Keep all non-common items and remove common items
# ==================================================

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.symmetric_difference_update(set2)
print(set1)

# Output (order may vary):
# {'banana', 'cherry', 'google', 'microsoft'}









# ==================================================
# 1. Create a Frozenset and Check Its Type
# ==================================================

x = frozenset({"apple", "banana", "cherry"})

print(x)
print(type(x))

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry'})
# <class 'frozenset'>


# ==================================================
# 2. Set vs Frozenset (Mutable vs Immutable)
# ==================================================

myset = {"apple", "banana", "cherry"}

myset.add("orange")
myset.remove("banana")

print(myset)

# Output (order may vary):
# {'apple', 'cherry', 'orange'}


# ==================================================
# 3. Frozenset Cannot Add or Remove Items
# ==================================================

myset = frozenset({"apple", "banana", "cherry"})

# myset.add("orange")       # AttributeError
# myset.remove("banana")    # AttributeError


# ==================================================
# 4. Create Frozenset from a List
# ==================================================

x = frozenset(["apple", "banana", "cherry", "apple"])

print(x)

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry'})


# ==================================================
# 5. copy() - Copy a Frozenset
# ==================================================

x = frozenset({"apple", "banana", "cherry"})

y = x.copy()

print(y)

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry'})


# ==================================================
# 6. difference() - Items in First Frozenset Only
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango"})

z = x.difference(y)

print(z)

# Output (order may vary):
# frozenset({'apple', 'cherry'})


# ==================================================
# 7. difference() - Using - Operator
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango"})

z = x - y

print(z)

# Output (order may vary):
# frozenset({'apple', 'cherry'})


# ==================================================
# 8. intersection() - Common Items
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango", "cherry"})

z = x.intersection(y)

print(z)

# Output (order may vary):
# frozenset({'banana', 'cherry'})


# ==================================================
# 9. intersection() - Using & Operator
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango", "cherry"})

z = x & y

print(z)

# Output (order may vary):
# frozenset({'banana', 'cherry'})


# ==================================================
# 10. isdisjoint() - No Common Items
# ==================================================

x = frozenset({"apple", "banana"})
y = frozenset({"mango", "orange"})

print(x.isdisjoint(y))

# Output:
# True


# ==================================================
# 11. isdisjoint() - Has Common Items
# ==================================================

x = frozenset({"apple", "banana"})
y = frozenset({"banana", "orange"})

print(x.isdisjoint(y))

# Output:
# False


# ==================================================
# 12. issubset() - Check Subset
# ==================================================

x = frozenset({1, 2})
y = frozenset({1, 2, 3, 4})

print(x.issubset(y))

# Output:
# True


# ==================================================
# 13. issubset() - Using <= Operator
# ==================================================

x = frozenset({1, 2})
y = frozenset({1, 2, 3, 4})

print(x <= y)

# Output:
# True


# ==================================================
# 14. Proper Subset - Using < Operator
# ==================================================

x = frozenset({1, 2})
y = frozenset({1, 2, 3, 4})

print(x < y)

# Output:
# True


# ==================================================
# 15. issuperset() - Check Superset
# ==================================================

x = frozenset({1, 2, 3, 4})
y = frozenset({1, 2})

print(x.issuperset(y))

# Output:
# True


# ==================================================
# 16. issuperset() - Using >= Operator
# ==================================================

x = frozenset({1, 2, 3, 4})
y = frozenset({1, 2})

print(x >= y)

# Output:
# True


# ==================================================
# 17. Proper Superset - Using > Operator
# ==================================================

x = frozenset({1, 2, 3, 4})
y = frozenset({1, 2})

print(x > y)

# Output:
# True


# ==================================================
# 18. symmetric_difference() - Non-Common Items
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango"})

z = x.symmetric_difference(y)

print(z)

# Output (order may vary):
# frozenset({'apple', 'cherry', 'mango'})


# ==================================================
# 19. symmetric_difference() - Using ^ Operator
# ==================================================

x = frozenset({"apple", "banana", "cherry"})
y = frozenset({"banana", "mango"})

z = x ^ y

print(z)

# Output (order may vary):
# frozenset({'apple', 'cherry', 'mango'})


# ==================================================
# 20. union() - Combine Frozensets
# ==================================================

x = frozenset({"apple", "banana"})
y = frozenset({"cherry", "banana"})

z = x.union(y)

print(z)

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry'})


# ==================================================
# 21. union() - Using | Operator
# ==================================================

x = frozenset({"apple", "banana"})
y = frozenset({"cherry", "banana"})

z = x | y

print(z)

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry'})


# ==================================================
# 22. Frozenset Cannot Use add(), remove(), discard(),
#     or clear()
# ==================================================

x = frozenset({"apple", "banana", "cherry"})

# x.add("mango")       # AttributeError
# x.remove("banana")   # AttributeError
# x.discard("apple")  # AttributeError
# x.clear()            # AttributeError


# ==================================================
# 23. Add an Item by Creating a New Frozenset
# ==================================================

x = frozenset({"apple", "banana", "cherry"})

x = x.union({"mango"})

print(x)

# Output (order may vary):
# frozenset({'apple', 'banana', 'cherry', 'mango'})

















# ==========================================
# 1. add()
# ==========================================

myset = {"apple", "banana"}
myset.add("cherry")
print(myset)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}


# ==========================================
# 2. clear()
# ==========================================

myset = {"apple", "banana", "cherry"}
myset.clear()
print(myset)

# Output:
# set()


# ==========================================
# 3. copy()
# ==========================================

myset = {"apple", "banana", "cherry"}
newset = myset.copy()
print(newset)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}


# ==========================================
# 4. difference()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set3 = set1.difference(set2)
print(set3)

# Output (order may vary):
# {'apple', 'cherry'}


# ==========================================
# 5. difference_update()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set1.difference_update(set2)
print(set1)

# Output (order may vary):
# {'apple', 'cherry'}


# ==========================================
# 6. discard()
# ==========================================

myset = {"apple", "banana", "cherry"}
myset.discard("banana")
print(myset)

# Output (order may vary):
# {'apple', 'cherry'}


# ==========================================
# 7. intersection()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set3 = set1.intersection(set2)
print(set3)

# Output:
# {'banana'}


# ==========================================
# 8. intersection_update()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set1.intersection_update(set2)
print(set1)

# Output:
# {'banana'}


# ==========================================
# 9. isdisjoint()
# ==========================================

set1 = {"apple", "banana"}
set2 = {"mango", "orange"}

print(set1.isdisjoint(set2))

# Output:
# True


# ==========================================
# 10. issubset()
# ==========================================

set1 = {1, 2}
set2 = {1, 2, 3, 4}

print(set1.issubset(set2))
print(set1 <= set2)
print(set1 < set2)

# Output:
# True
# True
# True


# ==========================================
# 11. issuperset()
# ==========================================

set1 = {1, 2, 3, 4}
set2 = {1, 2}

print(set1.issuperset(set2))
print(set1 >= set2)
print(set1 > set2)

# Output:
# True
# True
# True


# ==========================================
# 12. pop()
# ==========================================

myset = {"apple", "banana", "cherry"}

x = myset.pop()
print(x)
print(myset)

# Possible Output (order may vary):
# apple
# {'banana', 'cherry'}


# ==========================================
# 13. remove()
# ==========================================

myset = {"apple", "banana", "cherry"}
myset.remove("banana")
print(myset)

# Output (order may vary):
# {'apple', 'cherry'}


# ==========================================
# 14. symmetric_difference()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set3 = set1.symmetric_difference(set2)
print(set3)

# Output (order may vary):
# {'apple', 'cherry', 'mango'}


# ==========================================
# 15. symmetric_difference_update()
# ==========================================

set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "mango"}

set1.symmetric_difference_update(set2)
print(set1)

# Output (order may vary):
# {'apple', 'cherry', 'mango'}


# ==========================================
# 16. union()
# ==========================================

set1 = {"apple", "banana"}
set2 = {"banana", "cherry"}

set3 = set1.union(set2)
print(set3)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}


# ==========================================
# 17. update()
# ==========================================

set1 = {"apple", "banana"}
set2 = {"banana", "cherry"}

set1.update(set2)
print(set1)

# Output (order may vary):
# {'apple', 'banana', 'cherry'}