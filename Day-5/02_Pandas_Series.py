import pandas as pd
import numpy as np


# ==================================================
# 1. CREATING PANDAS SERIES
# ==================================================

# Creating an Empty Series
ser = pd.Series()
print(ser)


# Creating a Series from a NumPy Array
data = np.array(['g', 'e', 'e', 'k', 's'])

ser = pd.Series(data)
print(ser)


# Creating a Series from a List
data_list = ['g', 'e', 'e', 'k', 's']

ser = pd.Series(data_list)
print(ser)


# Creating a Series from a Dictionary
data_dict = {'Geeks': 10, 'for': 20, 'geeks': 30}

ser = pd.Series(data_dict)
print(ser)


# Creating a Series Using np.linspace()
ser = pd.Series(np.linspace(1, 10, 5))
print(ser)


# Creating a Series Using range()
ser = pd.Series(range(5, 15))
print(ser)


# Creating a Series Using List Comprehension and Custom Index
ser = pd.Series(
    range(1, 20, 3),
    index=[x for x in 'abcdefg']
)
print(ser)


# ==================================================
# 2. ACCESSING SERIES ELEMENTS
# ==================================================

# Accessing the First Element
data = np.array([
    'g', 'e', 'e', 'k', 's', 'f',
    'o', 'r', 'g', 'e', 'e', 'k', 's'
])

ser = pd.Series(data)
print(ser[0])


# Accessing the First 5 Elements
print(ser[:5])


# Accessing the Last 10 Elements
print(ser[-10:])


# Accessing a Single Element Using Custom Index Labels
data = np.array([
    'g', 'e', 'e', 'k', 's', 'f',
    'o', 'r', 'g', 'e', 'e', 'k', 's'
])

ser = pd.Series(
    data,
    index=[
        10, 11, 12, 13, 14,
        15, 16, 17, 18, 19, 20, 21, 22
    ]
)

print(ser[16])


# Accessing Multiple Elements Using Index Labels
print(ser[[10, 11, 12, 13, 14]])


# Accessing Elements Using Custom Labels
ser = pd.Series(
    np.arange(3, 9),
    index=['a', 'b', 'c', 'd', 'e', 'f']
)

print(ser[['a', 'd']])


# Creating a Series from a DataFrame Column
df = pd.read_csv("nba.csv")

ser = pd.Series(df['Name'])

print(ser.head(10))


# ==================================================
# 3. SERIES OPERATIONS
# ==================================================

# A. Arithmetic Operations on Series
s1 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
s2 = pd.Series([1, 2, 3], index=['a', 'b', 'c'])

result = s1 + s2
print(result)


# B. Comparison Operations on Series
s1 = pd.Series([10, 20, 30])
s2 = pd.Series([10, 25, 30])

result = s1 == s2
print(result)


# ==================================================
# 4. DATAFRAME OPERATIONS
# ==================================================

# A. Arithmetic Operations on DataFrames
df1 = pd.DataFrame({
    'A': [10, 20, 30],
    'B': [40, 50, 60]
})

df2 = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6]
})

result = df1 - df2
print(result)


# B. Comparison Operations on DataFrames
df1 = pd.DataFrame({
    'A': [10, 20, 30],
    'B': [40, 50, 60]
})

df2 = pd.DataFrame({
    'A': [5, 15, 35],
    'B': [30, 60, 55]
})

result = df1 > df2
print(result)


# ==================================================
# 5. LOGICAL OPERATIONS
# ==================================================

# Logical AND on Series
s1 = pd.Series([True, False, True])
s2 = pd.Series([False, False, True])

result = s1 & s2
print(result)


# Addition of DataFrames Containing Missing Values
df1 = pd.DataFrame({
    'A': [1, 2, None],
    'B': [4, None, 6]
})

df2 = pd.DataFrame({
    'A': [1, None, 3],
    'B': [None, 5, 6]
})

result = df1 + df2
print(result)


# ==================================================
# 6. ACCESSING AND MODIFYING SERIES INDEX
# ==================================================

# Accessing and Modifying the Index
data = pd.Series(
    [10, 20, 30, 40],
    index=['a', 'b', 'c', 'd']
)

# Accessing the index
print("Original Index:", data.index)

# Modifying the index
data.index = ['w', 'x', 'y', 'z']

print("Modified Series:\n", data)


# Assigning Duplicate Index Labels
series = pd.Series([
    'New York',
    'Chicago',
    'Toronto',
    'Lisbon'
])

series.index = ['City 1', 'City 1', 'City 3', 'City 3']

print(series)


# ==================================================
# 7. RETRIEVING INDEX LABELS
# ==================================================

# Retrieving Index Labels
Date = [
    '1/1/2018',
    '2/1/2018',
    '3/1/2018',
    '4/1/2018'
]

idx_name = ['Day 1', 'Day 2', 'Day 3', 'Day 4']

sr = pd.Series(data=Date, index=idx_name)

print(sr.index)


# Resetting the Index to Default
Date = [
    '1/1/2018',
    '2/1/2018',
    '3/1/2018',
    '4/1/2018'
]

idx_name = ['Day 1', 'Day 2', 'Day 3', 'Day 4']

sr = pd.Series(data=Date, index=idx_name)

sr.reset_index(drop=True, inplace=True)

print(sr)


# ==================================================
# 8. CREATING SERIES WITH DEFAULT AND CUSTOM INDEX
# ==================================================

# Creating a Series with Default Index
data = np.array(['a', 'b', 'c', 'd', 'e'])

s = pd.Series(data)
print(s)


# Creating a Series with a Custom Index
data = np.array(['a', 'b', 'c', 'd', 'e'])

s = pd.Series(
    data,
    index=[1000, 1001, 1002, 1003, 1004]
)

print(s)