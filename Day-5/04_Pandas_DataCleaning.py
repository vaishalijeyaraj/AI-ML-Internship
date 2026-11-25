import pandas as pd
import numpy as np


# ==================================================
# 1. DETECTING MISSING VALUES
# ==================================================

# Creating a DataFrame with Missing Values
data = {
    'Name': ['Amit', 'Sita', np.nan, 'Raj'],
    'Age': [25, np.nan, 22, 28]
}

df = pd.DataFrame(data)
print(df.isnull())


# Using isna()
print(df.isna())


# Using notnull()
print(df.notnull())


# Filtering Rows Containing Missing Values in Age
missing_data = df[df['Age'].isnull()]
print(missing_data)


# ==================================================
# 2. FILLING MISSING VALUES
# ==================================================

# Filling Missing Values with 0
df.fillna(0)


# Forward Filling Missing Values
df.ffill()


# Backward Filling Missing Values
df.bfill()


# Filling Missing Values in a Specific Column
df['Gender'] = df['Gender'].fillna('No Gender')


# ==================================================
# 3. REPLACING MISSING VALUES
# ==================================================

# Using replace()
data = pd.DataFrame({
    'Name': ['Amit', 'Sita', 'Raj'],
    'Age': [25, np.nan, 22]
})

data = data.replace(np.nan, -99)
print(data)


# ==================================================
# 4. INTERPOLATING MISSING VALUES
# ==================================================

# Using interpolate()
df = pd.DataFrame({
    'Marks': [10, 20, None, 40, 50]
})

print(df.interpolate())


# ==================================================
# 5. DROPPING MISSING VALUES
# ==================================================

# Dropping Rows Containing Missing Values
df.dropna()


# Dropping Rows Where All Values Are Missing
df.dropna(how='all')


# Dropping Columns Containing Missing Values
df.dropna(axis=1)


# Dropping Rows Containing Any Missing Value
df.dropna(axis=0, how='any')


# ==================================================
# 6. REMOVING DUPLICATE ROWS
# ==================================================

# Creating a Sample DataFrame
data = {
    "Name": ["Alice", "Bob", "Alice", "David"],
    "Age": [25, 30, 25, 40],
    "City": ["NY", "LA", "NY", "Chicago"]
}

df = pd.DataFrame(data)
print(df)


# Removing Duplicate Rows
df_cleaned = df.drop_duplicates()
print(df_cleaned)


# Syntax:
# DataFrame.drop_duplicates(
#     subset=None,
#     keep='first',
#     inplace=False
# )


# Removing Duplicates Based on a Specific Column
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Alice', 'David'],
    'Age': [25, 30, 25, 40],
    'City': ['NY', 'LA', 'SF', 'Chicago']
})

df_cleaned = df.drop_duplicates(subset=["Name"])
print(df_cleaned)


# Keeping the Last Duplicate
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Alice', 'David'],
    'Age': [25, 30, 25, 40],
    'City': ['NY', 'LA', 'NY', 'Chicago']
})

df_cleaned = df.drop_duplicates(keep='last')
print(df_cleaned)


# Removing All Duplicate Occurrences
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Alice', 'David'],
    'Age': [25, 30, 25, 40],
    'City': ['NY', 'LA', 'NY', 'Chicago']
})

df_cleaned = df.drop_duplicates(keep=False)
print(df_cleaned)


# Creating a New DataFrame Without Duplicates
df_cleaned = df.drop_duplicates()


# Modifying the Original DataFrame
df.drop_duplicates(inplace=True)


# Removing Duplicates Based on Multiple Columns
data = {
    "Name": ["Alice", "Bob", "Alice", "David", "Bob"],
    "Age": [25, 30, 25, 40, 30],
    "City": ["NY", "LA", "NY", "Chicago", "LA"]
}

df = pd.DataFrame(data)

df_cleaned = df.drop_duplicates(subset=["Name", "City"])
print(df_cleaned)


# ==================================================
# 7. CHANGING DATA TYPES
# ==================================================

# Converting Age from Integer to Float
data = {
    'Name': ['John', 'Alice', 'Bob', 'Eve', 'Charlie'],
    'Age': [25, 30, 22, 35, 28],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male'],
    'Salary': [50000, 55000, 40000, 70000, 48000]
}

df = pd.DataFrame(data)

# Convert Age column to float
df['Age'] = df['Age'].astype(float)

print(df.dtypes)


# Converting a Column to Datetime
df = pd.DataFrame({
    'Name': ['John', 'Alice', 'Bob'],
    'Join Date': ['2021-01-01', '2020-05-22', '2022-03-15']
})

# Convert Join Date to datetime
df['Join Date'] = pd.to_datetime(df['Join Date'])

print(df.dtypes)


# Converting Multiple Columns
data = {
    'Name': ['John', 'Alice', 'Bob'],
    'Age': [25, 30, 22],
    'Salary': [50000, 55000, 40000]
}

df = pd.DataFrame(data)

df = df.astype({
    'Age': 'float64',
    'Salary': 'str'
})

print(df.dtypes)


# Checking Data Types
print(df.dtypes)


# Displaying DataFrame Information
df.info()


# ==================================================
# 8. STRING OPERATIONS IN PANDAS
# ==================================================

# Creating a Sample DataFrame
data = {
    'Name': [
        'Lukas', 'Sofia', 'Hiroshi', 'Marta',
        'Yannis', np.nan, 'Elena'
    ],
    'City': [
        'Berlin', 'Madrid', 'Tokyo', 'Warsaw',
        'Athens', 'Oslo', 'Lisbon'
    ]
}

df = pd.DataFrame(data)
print(df)


# Converting Strings to Lowercase
print(df['Name'].str.lower())


# Converting Strings to Uppercase
print(df['Name'].str.upper())


# Removing Leading and Trailing Spaces
data = pd.Series(['  Rahul  ', ' Priya ', ' Arun'])

print(data.str.strip())


# Splitting Strings
print(df['Name'].str.split('a'))


# Finding String Length
print(df['Name'].str.len())


# Concatenating Strings
print(df['Name'].str.cat(sep=', '))


# Creating Dummy Variables
print(df['City'].str.get_dummies())


# Checking Whether Strings Start with a Character
print(df['Name'].str.startswith('E'))


# Checking Whether Strings End with a Character
print(df['Name'].str.endswith('a'))


# Replacing a String
print(df['Name'].str.replace('Elena', 'Emily'))


# Repeating Strings
print(df['Name'].str.repeat(2))


# Counting Occurrences of a Character
print(df['Name'].str.count('a'))


# Swapping Uppercase and Lowercase
print(df['Name'].str.swapcase())


# Checking Whether Strings Contain Only Numeric Characters
values = pd.Series(['123', 'Rahul', '4567', '12A'])

print(values.str.isnumeric())


# ==================================================
# 9. DETECTING MIXED DATA TYPES
# ==================================================

# Creating a DataFrame with Mixed Data Types
df = pd.DataFrame(
    [
        ['Tom', 10],
        ['Nick', '15'],
        ['Juli', 14.8]
    ],
    columns=['Name', 'Age']
)

print(df)


# Identifying Data Types in Each Column
for column in df.columns:
    print(column, ':', pd.api.types.infer_dtype(df[column]))


# ==================================================
# 10. FIXING MIXED DATA TYPES
# ==================================================

# Converting Age Column to Float
df['Age'] = df['Age'].astype(float)

print(df)
print(df.dtypes)


# Converting Age Column Using pd.to_numeric()
df['Age'] = pd.to_numeric(df['Age'])

print(df)
print(df.dtypes)