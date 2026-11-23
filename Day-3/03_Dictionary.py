# 1. Creating a dictionary

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(thisdict)


# 2. Accessing dictionary items

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(thisdict["brand"])
print(thisdict["model"])
print(thisdict["year"])


# 3. Ordered dictionary

mydict = {
    "name": "Alice",
    "age": 21,
    "city": "Chennai"
}

print(mydict)


# 4. Changing dictionary values

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict["year"] = 2020

print(thisdict)


# 5. Duplicate keys

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020
}

print(thisdict)


# 6. Dictionary length

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(len(thisdict))


# 7. Different data types in a dictionary

thisdict = {
    "brand": "Ford",
    "electric": False,
    "year": 1964,
    "colors": ["red", "white", "blue"]
}

print(thisdict)


# 8. Checking dictionary type

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(type(thisdict))


# 9. Creating dictionary using dict()

thisdict = dict(name="John", age=36, country="Norway")

print(thisdict)


# 10. Python collection data types

mylist = ["apple", "banana", "apple"]

mytuple = ("apple", "banana", "apple")

myset = {"apple", "banana", "apple"}

mydict = {
    "fruit1": "apple",
    "fruit2": "banana",
    "fruit3": "apple"
}















# 1. Accessing items using keys

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict["model"]

print(x)

print(thisdict["brand"])
print(thisdict["model"])
print(thisdict["year"])


# 2. Accessing items using get()

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict.get("model")

print(x)


# 3. Accessing a non-existent key

print(thisdict["color"])


# 4. Using get() with a non-existent key

print(thisdict.get("color"))


# 5. Using get() with a default value

x = thisdict.get("color", "Not available")

print(x)


# 6. Getting all keys using keys()

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.keys()

print(x)


# 7. Converting keys view into a list

x = list(car.keys())

print(x)


# 8. keys() view reflects dictionary changes

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.keys()

print(x)

car["color"] = "white"

print(x)


# 9. Getting all values using values()

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.values()

print(x)


# 10. values() view reflects value changes

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.values()

print(x)

car["year"] = 2020

print(x)


# 11. values() view reflects new items

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.values()

print(x)

car["color"] = "red"

print(x)


# 12. Getting all key-value pairs using items()

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.items()

print(x)


# 13. items() view reflects value changes

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.items()

print(x)

car["year"] = 2020

print(x)


# 14. items() view reflects new items

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.items()

print(x)

car["color"] = "red"

print(x)


# 15. Checking if a key exists using in

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

if "model" in thisdict:
    print("Yes, 'model' is one of the keys in the thisdict dictionary")


# 16. Checking a non-existent key

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

if "color" in thisdict:
    print("Color exists")


# 17. Checking keys vs values

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print("model" in thisdict)
print("Mustang" in thisdict)
print("Mustang" in thisdict.values())