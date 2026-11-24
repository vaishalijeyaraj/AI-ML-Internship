# ============================================================
# 1. IMPORT NUMPY
# ============================================================

# Import NumPy
import numpy as np

# Check NumPy version
print("NumPy Version:", np.__version__)

# Create an array
arr = np.array([10, 20, 30, 40, 50])

# Display the array
print("Array:", arr)


# ============================================================
# 2. CREATING NUMPY ARRAYS
# ============================================================

# Example 1: Creating an array using a list
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
print(type(arr))


# Example 2: Creating a 0-D array
import numpy as np

arr = np.array(42)

print(arr)
print(type(arr))
print(arr.ndim)


# Example 3: Creating a 1-D array
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
print(arr.ndim)


# Example 4: Creating a 2-D array
import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr)
print(arr.ndim)


# Example 5: Creating a 3-D array
import numpy as np

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[1, 2, 3], [4, 5, 6]]
])

print(arr)
print(arr.ndim)


# Example 6: Creating a 5-D array
import numpy as np

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)
print("Number of dimensions:", arr.ndim)


# ============================================================
# 3. ARRAY INDEXING
# ============================================================

# Example 1: Accessing the first element
import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[0])


# Example 2: Adding two array elements
import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[2] + arr[3])


# Example 3: Accessing the first row, second column
import numpy as np

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print(arr[0, 1])


# Example 4: Accessing an element in a 3-D array
import numpy as np

arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(arr[0, 1, 2])


# Example 5: Negative indexing in a 1-D array
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[-1])
print(arr[-2])
print(arr[-3])


# Example 6: Negative indexing in a 2-D array
import numpy as np

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print(arr[1, -1])


# ============================================================
# 4. ARRAY SLICING
# ============================================================

# Example 1: Slice elements from index 1 to index 5
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5])


# Example 2: Slice elements from index 4 to the end
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[4:])


# Example 3: Slice elements from the beginning to index 4
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[:4])


# Example 4: Negative slicing
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[-3:-1])


# Example 5: Return every other element from index 1 to index 5
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5:2])


# Example 6: Return every other element from the entire array
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[::2])


# Example 7: Select elements from the second row
import numpy as np

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print(arr[1, 1:4])


# Example 8: Select the same column from both rows
import numpy as np

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print(arr[0:2, 2])


# Example 9: Select a range of rows and columns
import numpy as np

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print(arr[0:2, 1:4])


# ============================================================
# 5. NUMPY DATA TYPES
# ============================================================

# Example 1: Integer array
import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr.dtype)


# Example 2: String array
import numpy as np

arr = np.array(['apple', 'banana', 'cherry'])

print(arr.dtype)


# Example 3: Create a string array
import numpy as np

arr = np.array([1, 2, 3, 4], dtype='S')

print(arr)
print(arr.dtype)


# Example 4: Define integer size
import numpy as np

arr = np.array([1, 2, 3, 4], dtype='i4')

print(arr)
print(arr.dtype)


# Example 5: Invalid data type conversion
import numpy as np

arr = np.array(['a', '2', '3'], dtype='i')


# ============================================================
# 6. CONVERTING DATA TYPES
# ============================================================

# Example 1: Float to Integer
import numpy as np

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype('i')

print(newarr)
print(newarr.dtype)


# Example 2: Using Python's int data type
import numpy as np

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype(int)

print(newarr)
print(newarr.dtype)


# Example 3: Integer to Boolean
import numpy as np

arr = np.array([1, 0, 3])

newarr = arr.astype(bool)

print(newarr)
print(newarr.dtype)


# ============================================================
# 7. COPY AND VIEW IN NUMPY
# ============================================================

# Example 1: Copy in NumPy
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.copy()

arr[0] = 42

print(arr)
print(x)


# Example 2: View in NumPy
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.view()

arr[0] = 42

print(arr)
print(x)


# Example 3: Changing the view
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.view()

x[0] = 31

print(arr)
print(x)


# Example 4: Checking the base of copy and view
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.copy()
y = arr.view()

print(x.base)
print(y.base)


# Example 5: Creating a view through slicing
arr = np.array([10, 20, 30, 40])

x = arr[1:3]

x[0] = 99

print(arr)


# ============================================================
# 8. NUMPY ARRAY SHAPE
# ============================================================

# Example 1: Shape of a 2-D array
import numpy as np

arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])

print(arr.shape)


# Example 2: Shape of 1-D, 2-D and 3-D arrays
import numpy as np

# 1-D array
arr1 = np.array([10, 20, 30, 40])

print(arr1.shape)


# 2-D array
arr2 = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr2.shape)


# 3-D array
arr3 = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(arr3.shape)


# Example 3: Shape of a 5-D array
import numpy as np

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)
print('Shape of array:', arr.shape)


# ============================================================
# 9. RESHAPING NUMPY ARRAYS
# ============================================================

# Example 1: Reshape From 1-D to 2-D
import numpy as np

arr = np.array([
    1, 2, 3, 4, 5, 6,
    7, 8, 9, 10, 11, 12
])

newarr = arr.reshape(4, 3)

print(newarr)


# Example 2: Reshape From 1-D to 3-D
import numpy as np

arr = np.array([
    1, 2, 3, 4, 5, 6,
    7, 8, 9, 10, 11, 12
])

newarr = arr.reshape(2, 3, 2)

print(newarr)


# Example 3: Invalid reshaping
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

newarr = arr.reshape(3, 3)

print(newarr)


# Example 4: Checking whether a reshaped array is a view
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

newarr = arr.reshape(2, 4)

print(newarr.base)


# Example 5: Using -1 in reshape
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

newarr = arr.reshape(2, 2, -1)

print(newarr)
print(newarr.shape)


# Example 6: Flattening a 2-D array into a 1-D array
import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

newarr = arr.reshape(-1)

print(newarr)


# ============================================================
# 10. ITERATING NUMPY ARRAYS
# ============================================================

# Example 1: Iterating through a 1-D array
import numpy as np

arr = np.array([1, 2, 3])

for x in arr:
    print(x)


# Example 2: Iterating through a 2-D array
import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

for x in arr:
    for y in x:
        print(y)


# Example 3: Iterating through a 3-D array
import numpy as np

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])

for x in arr:
    print(x)


# Example 4: Iterating through every element in a 3-D array
import numpy as np

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])

for x in arr:
    for y in x:
        for z in y:
            print(z)


# Example 5: Iterating Through a 3-D Array using nditer()
import numpy as np

arr = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

for x in np.nditer(arr):
    print(x)


# Example 6: Convert elements into strings while iterating
import numpy as np

arr = np.array([1, 2, 3])

for x in np.nditer(
    arr,
    flags=['buffered'],
    op_dtypes=['S']
):
    print(x)


# Example 7: Skip One Element
import numpy as np

arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])

for x in np.nditer(arr[:, ::2]):
    print(x)


# Example 8: Enumerating a 1-D Array
import numpy as np

arr = np.array([1, 2, 3])

for idx, x in np.ndenumerate(arr):
    print(idx, x)


# Example 9: Enumerating a 2-D Array
import numpy as np

arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])

for idx, x in np.ndenumerate(arr):
    print(idx, x)


