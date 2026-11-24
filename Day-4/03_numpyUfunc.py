# ============================================================
# 1. NUMPY UNIVERSAL FUNCTIONS (UFUNCS)
# ============================================================

# Method 2: With ufunc (Using NumPy add())
# NumPy provides a ufunc called add() that performs addition
# directly without explicitly writing a loop.

import numpy as np

x = [1, 2, 3, 4]
y = [4, 5, 6, 7]

z = np.add(x, y)

print(z)


# ------------------------------------------------------------
# Example 2: Create Your Own Addition ufunc
# ------------------------------------------------------------

import numpy as np

def myadd(x, y):
    return x + y

myadd = np.frompyfunc(myadd, 2, 1)

print(myadd([1, 2, 3, 4], [5, 6, 7, 8]))


# ------------------------------------------------------------
# Example 3: Check Whether a Function Is a ufunc
# ------------------------------------------------------------

# Check np.add

import numpy as np

print(type(np.add))


# Check np.concatenate()

import numpy as np

print(type(np.concatenate))


# Check a function that does not exist

import numpy as np

print(type(np.blahblah))


# ------------------------------------------------------------
# Using if-else to Check Whether a Function Is a ufunc
# ------------------------------------------------------------

import numpy as np

if type(np.add) == np.ufunc:
    print('add is ufunc')
else:
    print('add is not ufunc')


# ============================================================
# 2. NUMPY ARITHMETIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Addition – np.add()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 11, 12, 13, 14, 15])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.add(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Subtraction – np.subtract()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.subtract(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Multiplication – np.multiply()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.multiply(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Division – np.divide()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 5, 10, 8, 2, 33])

newarr = np.divide(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Power – np.power()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 5, 6, 8, 2, 3])

newarr = np.power(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Remainder – np.mod()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 7, 9, 8, 2, 33])

newarr = np.mod(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Remainder – np.remainder()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 7, 9, 8, 2, 33])

newarr = np.remainder(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Quotient and Remainder – np.divmod()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 7, 9, 8, 2, 33])

newarr = np.divmod(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Absolute Values – np.absolute()
# ------------------------------------------------------------

import numpy as np

arr = np.array([-1, -2, 1, 2, 3, -4])

newarr = np.absolute(arr)

print(newarr)


# ============================================================
# 3. NUMPY ARITHMETIC FUNCTIONS WITH CONDITIONS
# ============================================================

# Example: Addition using the where parameter

import numpy as np

arr1 = np.array([5, 10, 15, 20, 25])
arr2 = np.array([1, 2, 3, 4, 5])

newarr = np.add(arr1, arr2, where=arr1 > 10)

print(newarr)


# Check the Boolean condition

print(arr1 > 10)


# ------------------------------------------------------------
# Using where with out parameter
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([5, 10, 15, 20, 25])
arr2 = np.array([1, 2, 3, 4, 5])

newarr = np.zeros_like(arr1)

np.add(arr1, arr2, where=arr1 > 10, out=newarr)

print(newarr)


# ============================================================
# 4. NUMPY ROUNDING FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Truncation – np.trunc()
# ------------------------------------------------------------

import numpy as np

arr = np.trunc([-3.1666, 3.6667])

print(arr)


# ------------------------------------------------------------
# Fix – np.fix()
# ------------------------------------------------------------

import numpy as np

arr = np.fix([-3.1666, 3.6667])

print(arr)


# ------------------------------------------------------------
# Rounding – np.around()
# ------------------------------------------------------------

# Round 3.1666 to 2 decimal places

import numpy as np

arr = np.around(3.1666, 2)

print(arr)


# Another Example

import numpy as np

arr = np.around([3.14159, 5.67891, 7.12345], 2)

print(arr)


# ------------------------------------------------------------
# Floor – np.floor()
# ------------------------------------------------------------

import numpy as np

arr = np.floor([-3.1666, 3.6667])

print(arr)


# ------------------------------------------------------------
# Ceil – np.ceil()
# ------------------------------------------------------------

import numpy as np

arr = np.ceil([-3.1666, 3.6667])

print(arr)


# ============================================================
# 5. NUMPY LOGARITHMIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Logarithm at Base 2 – np.log2()
# ------------------------------------------------------------

import numpy as np

arr = np.arange(1, 10)

print(np.log2(arr))


# ------------------------------------------------------------
# Logarithm at Base 10 – np.log10()
# ------------------------------------------------------------

import numpy as np

arr = np.arange(1, 10)

print(np.log10(arr))


# ------------------------------------------------------------
# Natural Logarithm (Base e) – np.log()
# ------------------------------------------------------------

import numpy as np

arr = np.arange(1, 10)

print(np.log(arr))


# ------------------------------------------------------------
# Logarithm at a Custom Base
# ------------------------------------------------------------

from math import log
import numpy as np

nplog = np.frompyfunc(log, 2, 1)

print(nplog(100, 15))


# ------------------------------------------------------------
# Logarithm of Zero and Negative Numbers
# ------------------------------------------------------------

import numpy as np

arr = np.array([10, 0, -5])

print(np.log(arr))


# ============================================================
# 6. NUMPY SUMMATIONS
# ============================================================

# ------------------------------------------------------------
# Cumulative Sum – np.cumsum()
# ------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3])

newarr = np.cumsum(arr)

print(newarr)


# ------------------------------------------------------------
# Addition, Sum, and Cumulative Sum
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([1, 2, 3])

print(np.add(arr1, arr2))

print(np.sum([arr1, arr2]))

print(np.cumsum(arr1))


# ============================================================
# 7. NUMPY PRODUCTS
# ============================================================

# ------------------------------------------------------------
# Product of Array Elements – np.prod()
# ------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4])

x = np.prod(arr)

print(x)


# ------------------------------------------------------------
# Product of Two Arrays
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

x = np.prod([arr1, arr2])

print(x)


# ------------------------------------------------------------
# Product Using Axis
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

newarr = np.prod([arr1, arr2], axis=1)

print(newarr)


# ------------------------------------------------------------
# Cumulative Product – np.cumprod()
# ------------------------------------------------------------

import numpy as np

arr = np.array([5, 6, 7, 8])

newarr = np.cumprod(arr)

print(newarr)


# ------------------------------------------------------------
# Difference Between prod() and cumprod()
# ------------------------------------------------------------

arr = np.array([1, 2, 3, 4])

print(np.prod(arr))

print(np.cumprod(arr))


# ============================================================
# 8. NUMPY DIFFERENCES
# ============================================================

# ------------------------------------------------------------
# Difference Between Elements – np.diff()
# ------------------------------------------------------------

import numpy as np

arr = np.array([10, 15, 25, 5])

newarr = np.diff(arr)

print(newarr)


# ------------------------------------------------------------
# Repeated Differences – n Parameter
# ------------------------------------------------------------

import numpy as np

arr = np.array([10, 15, 25, 5])

newarr = np.diff(arr, n=2)

print(newarr)


# ------------------------------------------------------------
# Difference Between n=1 and n=2
# ------------------------------------------------------------

arr = np.array([10, 15, 25, 5])

print(np.diff(arr, n=1))

print(np.diff(arr, n=2))


# ============================================================
# 9. NUMPY LCM (LEAST COMMON MULTIPLE)
# ============================================================

# ------------------------------------------------------------
# LCM of Two Numbers – np.lcm()
# ------------------------------------------------------------

import numpy as np

num1 = 4
num2 = 6

x = np.lcm(num1, num2)

print(x)


# ------------------------------------------------------------
# LCM of Array Elements – np.lcm.reduce()
# ------------------------------------------------------------

import numpy as np

arr = np.array([3, 6, 9])

x = np.lcm.reduce(arr)

print(x)


# Same Idea as np.lcm.reduce()

np.lcm.reduce([3, 6, 9])

# Same idea as:

np.lcm(np.lcm(3, 6), 9)


# ------------------------------------------------------------
# LCM of Numbers from 1 to 10
# ------------------------------------------------------------

import numpy as np

arr = np.arange(1, 11)

x = np.lcm.reduce(arr)

print(x)


# ============================================================
# 10. NUMPY GCD (GREATEST COMMON DIVISOR)
# ============================================================

# ------------------------------------------------------------
# GCD of Two Numbers – np.gcd()
# ------------------------------------------------------------

import numpy as np

num1 = 6
num2 = 9

x = np.gcd(num1, num2)

print(x)


# ------------------------------------------------------------
# GCD of Array Elements – np.gcd.reduce()
# ------------------------------------------------------------

import numpy as np

arr = np.array([20, 8, 32, 36, 16])

x = np.gcd.reduce(arr)

print(x)


# ============================================================
# 11. NUMPY TRIGONOMETRIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Sine – np.sin()
# ------------------------------------------------------------

import numpy as np

x = np.sin(np.pi / 2)

print(x)


# ------------------------------------------------------------
# Cosine – np.cos()
# ------------------------------------------------------------

import numpy as np

x = np.cos(np.pi)

print(x)


# ------------------------------------------------------------
# Tangent – np.tan()
# ------------------------------------------------------------

import numpy as np

x = np.tan(np.pi / 4)

print(x)


# ------------------------------------------------------------
# Convert Degrees to Radians – np.deg2rad()
# ------------------------------------------------------------

import numpy as np

arr = np.array([90, 180, 270, 360])

x = np.deg2rad(arr)

print(x)


# ------------------------------------------------------------
# Convert Radians to Degrees – np.rad2deg()
# ------------------------------------------------------------

import numpy as np

arr = np.array([
    np.pi / 2,
    np.pi,
    1.5 * np.pi,
    2 * np.pi
])

x = np.rad2deg(arr)

print(x)


# ============================================================
# 12. NUMPY INVERSE TRIGONOMETRIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Inverse Sine – np.arcsin()
# ------------------------------------------------------------

import numpy as np

x = np.arcsin(1.0)

print(x)


# ------------------------------------------------------------
# Inverse Cosine – np.arccos()
# ------------------------------------------------------------

import numpy as np

x = np.arccos(0)

print(x)


# ------------------------------------------------------------
# Inverse Tangent – np.arctan()
# ------------------------------------------------------------

import numpy as np

x = np.arctan(1)

print(x)


# ------------------------------------------------------------
# Inverse Sine with an Array
# ------------------------------------------------------------

import numpy as np

arr = np.array([1, -1, 0.1])

x = np.arcsin(arr)

print(x)


# ============================================================
# 13. NUMPY HYPOT FUNCTION
# ============================================================

# Hypotenuse – np.hypot()

import numpy as np

base = 3
perp = 4

x = np.hypot(base, perp)

print(x)


# ============================================================
# 14. NUMPY HYPERBOLIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Hyperbolic Sine – np.sinh()
# ------------------------------------------------------------

import numpy as np

x = np.sinh(np.pi / 2)

print(x)


# ------------------------------------------------------------
# Hyperbolic Cosine – np.cosh()
# ------------------------------------------------------------

import numpy as np

x = np.cosh(np.pi)

print(x)


# ------------------------------------------------------------
# Hyperbolic Tangent – np.tanh()
# ------------------------------------------------------------

import numpy as np

x = np.tanh(1)

print(x)


# ============================================================
# 15. NUMPY SET FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# Unique Values – np.unique()
# ------------------------------------------------------------

import numpy as np

arr = np.array([1, 1, 1, 2, 3, 4, 5, 5, 6, 7])

x = np.unique(arr)

print(x)


# ------------------------------------------------------------
# Union – np.union1d()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])

newarr = np.union1d(arr1, arr2)

print(newarr)


# ------------------------------------------------------------
# Intersection – np.intersect1d()
# ------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])

newarr = np.intersect1d(
    arr1, arr2, assume_unique=True
)

print(newarr)


# ------------------------------------------------------------
# Set Difference – np.setdiff1d()
# ------------------------------------------------------------

import numpy as np

set1 = np.array([1, 2, 3, 4])
set2 = np.array([3, 4, 5, 6])

newarr = np.setdiff1d(
    set1, set2, assume_unique=True
)

print(newarr)


# ------------------------------------------------------------
# Symmetric Difference – np.setxor1d()
# ------------------------------------------------------------

import numpy as np

set1 = np.array([1, 2, 3, 4])
set2 = np.array([3, 4, 5, 6])

newarr = np.setxor1d(
    set1, set2, assume_unique=True
)

print(newarr)