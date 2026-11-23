# ============================================================
# PYTHON MODULES — PHASE 1: BASICS
# ============================================================


# ============================================================
# TOPIC 1: INTRODUCTION TO MODULES
# ============================================================

# File: calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b





# ============================================================
# TOPIC 2: import STATEMENT
# ============================================================

import math

print(math.sqrt(25))
print(math.pi)
print(math.factorial(5))

# Output:
# 5.0
# 3.141592653589793
# 120


import random

number = random.randint(1, 10)
print(number)

# Possible output:
# 7  (any integer from 1 to 10)


# ============================================================
# TOPIC 3: from ... import STATEMENT
# ============================================================

from math import sqrt

print(sqrt(64))

# Output:
# 8.0


from math import sqrt, factorial, pi

print(sqrt(81))
print(factorial(4))
print(pi)

# Output:
# 9.0
# 24
# 3.141592653589793


# ============================================================
# TOPIC 4: as KEYWORD (ALIASES)
# ============================================================

import math as m

print(m.sqrt(36))
print(m.pi)

# Output:
# 6.0
# 3.141592653589793


from math import factorial as fact

print(fact(5))
print(fact(3))

# Output:
# 120
# 6


# Common alias conventions (typically used with external libraries):
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt


# ============================================================
# TOPIC 5: BUILT-IN / STANDARD LIBRARY MODULES
# ============================================================

# math

import math

print(math.ceil(4.2))
print(math.floor(4.8))
print(math.pow(2, 3))

# Output:
# 5
# 4
# 8.0


# random

import random

fruits = ["apple", "banana", "mango", "orange"]

print(random.choice(fruits))

# Possible output:
# mango


# datetime

import datetime

today = datetime.date.today()

print(today)
print(today.year)
print(today.month)
print(today.day)

# Output (example):
# 2026-11-23
# 2026
# 11
# 23


# os

import os

print(os.getcwd())

# Possible output (example):
# C:\Users\Dell\Documents\Python


# Other useful standard library modules:
# sys
# json
# statistics


# ============================================================
# TOPIC 6: MODULE vs SCRIPT
# ============================================================

# File: greetings.py

def greet(name):
    return f"Hello, {name}!"

print("Greetings file executed")


# Running directly:
# Command: python greetings.py
#
# Output:
# Greetings file executed



# ============================================================
# BONUS: if __name__ == "__main__"
# ============================================================

# File: greetings.py

def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print("Greetings file executed")


# Running greetings.py directly:
# Command: python greetings.py
#
# Output:
# Greetings file executed

