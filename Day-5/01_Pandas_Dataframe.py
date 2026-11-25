# ============================================================
# 1. CREATING A PANDAS DATAFRAME
# ============================================================

import pandas

mydataset = {
    'cars': ["BMW", "Volvo", "Ford"],
    'passings': [3, 7, 2]
}

myvar = pandas.DataFrame(mydataset)

print(myvar)


# ============================================================
# 2. CHECKING PANDAS VERSION
# ============================================================

import pandas as pd

print(pd.__version__)


# ============================================================
# 3. CREATING A PANDAS SERIES
# ============================================================

# Example 1: Create a Series from a List

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)


# Accessing a Series Element

print(myvar[0])


# ------------------------------------------------------------
# Example 2: Creating a Series with Custom Index
# ------------------------------------------------------------

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a, index=["x", "y", "z"])

print(myvar)


# Accessing an Element Using a Custom Index

print(myvar["y"])


# ------------------------------------------------------------
# Example 3: Creating a Series from a Dictionary
# ------------------------------------------------------------

import pandas as pd

calories = {
    "day1": 420,
    "day2": 380,
    "day3": 390
}

myvar = pd.Series(calories)

print(myvar)


# Selecting Specific Dictionary Entries

import pandas as pd

calories = {
    "day1": 420,
    "day2": 380,
    "day3": 390
}

myvar = pd.Series(calories, index=["day1", "day2"])

print(myvar)


# ============================================================
# 4. CREATING A PANDAS DATAFRAME FROM A DICTIONARY
# ============================================================

import pandas as pd

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}

myvar = pd.DataFrame(data)

print(myvar)


# Loading Data into a DataFrame

import pandas as pd

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}

df = pd.DataFrame(data)

print(df)


# ============================================================
# 5. LOCATING ROWS USING loc[]
# ============================================================

# Example 1: Return Row 0

print(df.loc[0])


# Example 2: Return Rows 0 and 1

print(df.loc[[0, 1]])


# ------------------------------------------------------------
# Creating a DataFrame with Custom Index
# ------------------------------------------------------------

import pandas as pd

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}

df = pd.DataFrame(
    data,
    index=["day1", "day2", "day3"]
)

print(df)


# Accessing a Row Using Its Custom Index

print(df.loc["day2"])


# ============================================================
# 6. READING CSV FILES
# ============================================================

import pandas as pd

df = pd.read_csv("data.csv")

print(df)


# ------------------------------------------------------------
# Displaying the Entire DataFrame Using to_string()
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print(df.to_string())


# ------------------------------------------------------------
# Reading a CSV File
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print(df)


# ============================================================
# 7. PANDAS DISPLAY OPTIONS
# ============================================================

# Example 1: Check Maximum Rows

import pandas as pd

print(pd.options.display.max_rows)


# Example 2: Change Maximum Rows

import pandas as pd

pd.options.display.max_rows = 9999

df = pd.read_csv("data.csv")

print(df)


# ============================================================
# 8. READING JSON FILES
# ============================================================

import pandas as pd

df = pd.read_json("data.json")

print(df.to_string())


# ------------------------------------------------------------
# Creating a DataFrame from a Dictionary
# ------------------------------------------------------------

import pandas as pd

data = {
    "Duration": {
        "0": 60,
        "1": 60,
        "2": 60,
        "3": 45,
        "4": 45,
        "5": 60
    },
    "Pulse": {
        "0": 110,
        "1": 117,
        "2": 103,
        "3": 109,
        "4": 117,
        "5": 102
    },
    "Maxpulse": {
        "0": 130,
        "1": 145,
        "2": 135,
        "3": 175,
        "4": 148,
        "5": 127
    },
    "Calories": {
        "0": 409,
        "1": 479,
        "2": 340,
        "3": 282,
        "4": 406,
        "5": 300
    }
}

df = pd.DataFrame(data)

print(df)


# ============================================================
# 9. VIEWING DATA USING head() AND tail()
# ============================================================

import pandas as pd

df = pd.read_csv("data.csv")

# Display the first 10 rows

print(df.head(10))


# Display the last 5 rows

print(df.tail())


# Display the first 5 rows

print(df.head())


# Display the last 10 rows

print(df.tail(10))


# ============================================================
# 10. INFORMATION ABOUT A DATAFRAME
# ============================================================

# Display DataFrame Information

print(df.info())


# ============================================================
# 11. HANDLING MISSING DATA
# ============================================================

# ------------------------------------------------------------
# Removing Rows with Missing Values – dropna()
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

new_df = df.dropna()

print(new_df.to_string())


# ------------------------------------------------------------
# Using inplace=True
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df.dropna(inplace=True)

print(df.to_string())


# ------------------------------------------------------------
# Filling Missing Values with a Single Value
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df.fillna(130, inplace=True)


# ------------------------------------------------------------
# Filling Missing Values in a Specific Column
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df.fillna({"Calories": 130}, inplace=True)


# ------------------------------------------------------------
# Filling Missing Values Using Mean
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

x = df["Calories"].mean()

df.fillna({"Calories": x}, inplace=True)


# ------------------------------------------------------------
# Filling Missing Values Using Median
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

x = df["Calories"].median()

df.fillna({"Calories": x}, inplace=True)


# ------------------------------------------------------------
# Filling Missing Values Using Mode
# ------------------------------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

x = df["Calories"].mode()[0]

df.fillna({"Calories": x}, inplace=True)


# ============================================================
# 12. CONVERTING DATA INTO THE CORRECT FORMAT
# ============================================================

# Converting a Column into DateTime Format

import pandas as pd

df = pd.read_csv("data.csv")

df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed"
)

print(df.to_string())


# Removing Rows with Missing Dates

df.dropna(subset=["Date"], inplace=True)


# ============================================================
# 13. FIXING WRONG DATA
# ============================================================

# ------------------------------------------------------------
# Replacing an Incorrect Value Manually
# ------------------------------------------------------------

df.loc[7, "Duration"] = 45


# ------------------------------------------------------------
# Replacing Incorrect Values Using a Loop
# ------------------------------------------------------------

for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120


# ------------------------------------------------------------
# Removing Rows with Incorrect Values
# ------------------------------------------------------------

for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.drop(x, inplace=True)


# ============================================================
# 14. REMOVING DUPLICATE DATA
# ============================================================

# Checking Duplicate Rows

print(df.duplicated())


# Removing Duplicate Rows

df.drop_duplicates(inplace=True)


# ============================================================
# 15. CORRELATION
# ============================================================

# Finding Correlation Between Columns

df.corr()


# ============================================================
# 16. PANDAS PLOTTING
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

df.plot()

plt.show()


# ------------------------------------------------------------
# Scatter Plot
# ------------------------------------------------------------

df.plot(
    kind="scatter",
    x="Duration",
    y="Calories"
)

plt.show()


# ------------------------------------------------------------
# Histogram
# ------------------------------------------------------------

df["Duration"].plot(kind="hist")

plt.show()


# ============================================================
# 17. CREATING AN EMPTY DATAFRAME
# ============================================================

import pandas as pd

df = pd.DataFrame()

print(df)


# ============================================================
# 18. CREATING A DATAFRAME FROM A LIST
# ============================================================

import pandas as pd

lst = [
    'Geeks',
    'For',
    'Geeks',
    'is',
    'portal',
    'for',
    'Geeks'
]

df = pd.DataFrame(lst)

print(df)


# ============================================================
# 19. CREATING A DATAFRAME FROM NUMPY ARRAYS
# ============================================================

import numpy as np
import pandas as pd

data = {
    'A': np.array([1, 4, 7]),
    'B': np.array([2, 5, 8]),
    'C': np.array([3, 6, 9])
}

df = pd.DataFrame(data)

print(df)


# ============================================================
# 20. CREATING A DATAFRAME FROM A LIST OF DICTIONARIES
# ============================================================

import pandas as pd

data = [
    {'name': 'Mike', 'degree': 'MBA', 'score': 90},
    {'name': 'Dan', 'degree': 'BCA', 'score': 40},
    {'name': 'Emilia', 'degree': 'M.Tech', 'score': 80}
]

df = pd.DataFrame(data)

print(df)


# ------------------------------------------------------------
# Dictionaries with Different Keys
# ------------------------------------------------------------

data = [
    {'b': 2, 'c': 3},
    {'a': 10, 'b': 20, 'c': 30}
]

df = pd.DataFrame(
    data,
    index=['first', 'second']
)

print(df)


# ============================================================
# 21. SELECTING SPECIFIC COLUMNS FROM A DATAFRAME
# ============================================================

import pandas as pd

original_df = pd.DataFrame({
    'Name': ['Tom', 'Nick', 'Krish', 'Jack'],
    'Age': [20, 21, 19, 18]
})

new_df = original_df[['Name']]

print(new_df)


# ============================================================
# 22. CREATING A DATAFRAME FROM PANDAS SERIES
# ============================================================

import pandas as pd

d = {
    'one': pd.Series(
        [10, 20, 30, 40],
        index=['a', 'b', 'c', 'd']
    ),
    'two': pd.Series(
        [10, 20, 30, 40],
        index=['a', 'b', 'c', 'd']
    )
}

df = pd.DataFrame(d)

print(df)


# ============================================================
# 23. CREATING A DATAFRAME USING zip()
# ============================================================

import pandas as pd

Name = ['tom', 'krish', 'nick', 'juli']
Age = [25, 30, 26, 22]

list_of_tuples = list(zip(Name, Age))

df = pd.DataFrame(
    list_of_tuples,
    columns=['Name', 'Age']
)

print(df)


# ============================================================
# 24. ACCESSING AND CHANGING DATAFRAME INDEX
# ============================================================

# ------------------------------------------------------------
# Viewing the Existing Index
# ------------------------------------------------------------

import pandas as pd

data = {
    'Name': ['Jake', 'Eve', 'Charlie'],
    'Age': [22, 35, 28],
    'Gender': ['Male', 'Female', 'Male'],
    'Salary': [40000, 70000, 48000]
}

df = pd.DataFrame(data)

print(df.index)


# ------------------------------------------------------------
# Setting a Custom Index
# ------------------------------------------------------------

import pandas as pd

data = {
    'Name': ['Jake', 'Mike'],
    'Age': [25, 30],
    'Salary': [50000, 55000]
}

df = pd.DataFrame(data)

res = df.set_index('Name')

print(res)


# ------------------------------------------------------------
# Resetting the Index
# ------------------------------------------------------------

import pandas as pd

data = {
    'Name': ['Jake', 'Maria', 'Sam'],
    'Age': [25, 30, 22]
}

df = pd.DataFrame(data)

res = df.reset_index(drop=True)

print(res)


# ------------------------------------------------------------
# Accessing Rows Using loc[]
# ------------------------------------------------------------

import pandas as pd

data = {
    'age': [25, 30],
    'city': ['NY', 'LA']
}

df = pd.DataFrame(
    data,
    index=['Alice', 'Bob']
)

row = df.loc['Alice']

print(row)


# ------------------------------------------------------------
# Changing the Index
# ------------------------------------------------------------

import pandas as pd

data = {
    'Name': ['Jake', 'Mike', 'Sam'],
    'Age': [25, 30, 22],
    'Salary': [50000, 55000, 40000]
}

df = pd.DataFrame(data)

res = df.set_index('Age')

print(res)


# ============================================================
# 25. ACCESSING DATA IN A DATAFRAME
# ============================================================

# Creating a Sample DataFrame

import pandas as pd

data = {
    'Name': ['John', 'Alice', 'Bob', 'Eve', 'Charlie'],
    'Age': [25, 30, 22, 35, 28],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male'],
    'Salary': [50000, 55000, 40000, 70000, 48000]
}

df = pd.DataFrame(data)

print(df)


# ------------------------------------------------------------
# Accessing a Single Column
# ------------------------------------------------------------

# Access the Age column

age_column = df['Age']

print(age_column)


# ------------------------------------------------------------
# Accessing Rows by Index
# ------------------------------------------------------------

# Access the second row using iloc[]

second_row = df.iloc[1]

print(second_row)


# ------------------------------------------------------------
# Accessing Multiple Rows and Columns Using loc[]
# ------------------------------------------------------------

# Access first three rows and Name and Age columns

subset = df.loc[0:2, ['Name', 'Age']]

print(subset)


# ------------------------------------------------------------
# Accessing Rows Based on Conditions
# ------------------------------------------------------------

# Access rows where Age is greater than 25

filtered_data = df[df['Age'] > 25]

print(filtered_data)


# ------------------------------------------------------------
# Accessing a Single Value Using at[]
# ------------------------------------------------------------

# Access Salary of the row with index label 2

salary = df.at[2, 'Salary']

print(salary)


# ------------------------------------------------------------
# Accessing a Single Value Using iat[]
# ------------------------------------------------------------

# Access value at row position 2 and column position 3

salary = df.iat[2, 3]

print(salary)


# ============================================================
# 26. SELECTING DATA USING loc[] AND iloc[]
# ============================================================

# These examples use the existing DataFrame named data.


# ------------------------------------------------------------
# Selecting a Single Column
# ------------------------------------------------------------

first = data["Age"]

print(first.head(5))


# ------------------------------------------------------------
# Selecting Multiple Columns
# ------------------------------------------------------------

first = data[["Age", "College", "Salary"]]

print(first.head(5))


# ------------------------------------------------------------
# Selecting a Single Row Using loc[]
# ------------------------------------------------------------

row = data.loc["Avery Bradley"]

print(row)


# ------------------------------------------------------------
# Selecting Multiple Rows Using loc[]
# ------------------------------------------------------------

rows = data.loc[["Avery Bradley", "R.J. Hunter"]]

print(rows)


# ------------------------------------------------------------
# Selecting Specific Rows and Columns Using loc[]
# ------------------------------------------------------------

selection = data.loc[
    ["Avery Bradley", "R.J. Hunter"],
    ["Team", "Number", "Position"]
]

print(selection)


# ------------------------------------------------------------
# Selecting All Rows and Specific Columns
# ------------------------------------------------------------

all_rows_specific_columns = data.loc[
    :, ["Team", "Position", "Salary"]
]

print(all_rows_specific_columns)


# ------------------------------------------------------------
# Selecting a Single Row Using iloc[]
# ------------------------------------------------------------

row = data.iloc[3]

print(row)


# ------------------------------------------------------------
# Selecting Multiple Rows Using iloc[]
# ------------------------------------------------------------

rows = data.iloc[[3, 5, 7]]

print(rows)


# ------------------------------------------------------------
# Selecting Specific Rows and Columns Using iloc[]
# ------------------------------------------------------------

selection = data.iloc[[3, 4], [1, 2]]

print(selection)


# ------------------------------------------------------------
# Selecting All Rows and Specific Columns Using iloc[]
# ------------------------------------------------------------

selection = data.iloc[:, [1, 2]]

print(selection)


# ------------------------------------------------------------
# Accessing a Single Value Using at[]
# ------------------------------------------------------------

value = data.at["Avery Bradley", "Age"]

print(value)


# ------------------------------------------------------------
# Filtering Using query()
# ------------------------------------------------------------

result = data.query("Age > 25 and College == 'Duke'")

print(result)


# ============================================================
# 27. REMOVING COLUMNS USING pop()
# ============================================================

# ------------------------------------------------------------
# Basic Example
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    'name': ['Alice', 'Bob'],
    'age': [25, 30],
    'city': ['New York', 'Paris']
})

a = df.pop('age')

print(a)

print(df)


# ------------------------------------------------------------
# Removing a Non-Existing Column
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    'product': ['Book', 'Pen'],
    'price': [100, 10]
})

df.pop('quantity')


# ------------------------------------------------------------
# Using pop() Inside a Loop
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    'A': [1, 2],
    'B': [3, 4],
    'C': [5, 6]
})

while not df.empty:
    col = df.columns[0]
    val = df.pop(col)

    print(col, val)


# ------------------------------------------------------------
# Moving a Column from One DataFrame to Another
# ------------------------------------------------------------

import pandas as pd

df1 = pd.DataFrame({
    'x': [10, 20],
    'y': [30, 40]
})

df2 = pd.DataFrame()

df2['y'] = df1.pop('y')

print(df1)

print(df2)


# ============================================================
# 28. CROSS-SECTION SELECTION USING xs()
# ============================================================

# Example 1: Using xs() with a Series

import pandas as pd

sr = pd.Series([
    'New York',
    'Chicago',
    'Toronto',
    'Lisbon',
    'Rio'
])

sr.index = [
    'City 1',
    'City 2',
    'City 3',
    'City 4',
    'City 5'
]

print(sr.xs(key='City 4'))


# ============================================================
# 29. GETTING DATA USING get()
# ============================================================

import pandas as pd

df = pd.read_csv("nba.csv")

salary = df.get("Salary")

print(salary)


# ------------------------------------------------------------
# Getting Multiple Columns
# ------------------------------------------------------------

df.get(["Salary", "Team", "Name"])


# ------------------------------------------------------------
# Getting a Non-Existing Column with a Default Value
# ------------------------------------------------------------

df.get("Bonus", default="Column not found")


# ============================================================
# 30. FILTERING DATA USING isin()
# ============================================================

import pandas as pd

data = pd.read_csv("employees.csv")

new = data["Gender"].isin(["Male"])

filtered_data = data[new]

print(filtered_data)


# ------------------------------------------------------------
# Filtering Using Multiple Conditions
# ------------------------------------------------------------

filter1 = data["Gender"].isin(["Female"])

filter2 = data["Team"].isin([
    "Engineering",
    "Distribution",
    "Finance"
])

filtered_data = data[filter1 & filter2]

print(filtered_data)


# ============================================================
# 31. REPLACING VALUES USING where()
# ============================================================

# ------------------------------------------------------------
# Example 1: Replacing Negative Values with NaN
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    'A': [1, -2, 3],
    'B': [-1, 5, -6]
})

res = df.where(df > 0)

print(res)


# ------------------------------------------------------------
# Example 2: Replacing Negative Values with 0
# ------------------------------------------------------------

df = pd.DataFrame({
    'A': [1, -2, 3],
    'B': [-1, 5, -6]
})

res = df.where(df > 0, other=0)

print(res)


# ------------------------------------------------------------
# Example 3: Using inplace=True
# ------------------------------------------------------------

df = pd.DataFrame({
    'A': [2, -3, 4],
    'B': [-5, 6, -7]
})

df.where(df > 0, inplace=True)

print(df)


# ------------------------------------------------------------
# Example 4: Using a Condition on a Single Column
# ------------------------------------------------------------

df = pd.DataFrame({
    'Score': [45, 85, 60, 30]
})

condition = df['Score'] >= 50

res = df.where(condition, other='Fail')

print(res)


# ============================================================
# 32. REPLACING VALUES USING mask()
# ============================================================

# ------------------------------------------------------------
# Example 1: Replacing Values Greater Than 10
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    "A": [12, 4, 5, 44, 1],
    "B": [5, 2, 54, 3, 2],
    "C": [20, 16, 7, 3, 8],
    "D": [14, 3, 17, 2, 6]
})

res = df.mask(df > 10, -25)

print(res)


# ------------------------------------------------------------
# Example 2: Replacing Missing Values
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    "A": [12, 4, 5, None, 1],
    "B": [7, 2, 54, 3, None],
    "C": [20, 16, 11, 3, 8],
    "D": [14, 3, None, 2, 6]
})

res = df.mask(df.isna(), 1000)

print(res)


# ============================================================
# 33. INSERTING COLUMNS USING insert()
# ============================================================

# ------------------------------------------------------------
# Example 1: Inserting a Column at a Specific Position
# ------------------------------------------------------------

import pandas as pd

df = pd.DataFrame({
    'A': [1, 2],
    'B': [3, 4]
})

df.insert(1, 'C', [5, 6])

print(df)


# ------------------------------------------------------------
# Example 2: Inserting a Single Value
# ------------------------------------------------------------

df = pd.DataFrame({
    'A': [1, 2]
})

df.insert(1, 'B', 100)

print(df)


# ------------------------------------------------------------
# Example 3: Allowing Duplicate Column Names
# ------------------------------------------------------------

df = pd.DataFrame({
    'A': [1, 2]
})

df.insert(
    1,
    'A',
    [3, 4],
    allow_duplicates=True
)

print(df)


# ------------------------------------------------------------
# Example 4: Inserting a Column at the Beginning
# ------------------------------------------------------------

df = pd.DataFrame({
    'B': [10, 20],
    'C': [30, 40]
})

df.insert(0, 'A', [1, 2])

print(df)


# ------------------------------------------------------------
# Example 5: Inserting a Column at the End
# ------------------------------------------------------------

df = pd.DataFrame({
    'X': [1, 2]
})

df.insert(
    len(df.columns),
    'Y',
    [9, 8]
)

print(df)


# ------------------------------------------------------------
# Example 6: Inserting a Column with an Existing Name
# ------------------------------------------------------------

df = pd.DataFrame({
    'A': [1, 2]
})

df.insert(1, 'A', [3, 4])


# ============================================================
# 34. FILTERING DATA USING MULTIPLE CONDITIONS
# ============================================================

# These examples use an existing DataFrame named dataFrame.


# ------------------------------------------------------------
# Example 1: Using loc[]
# ------------------------------------------------------------

result = dataFrame.loc[
    (dataFrame['Salary'] >= 100000) &
    (dataFrame['Age'] < 40) &
    (dataFrame['JOB'].str.startswith('D')),
    ['Name', 'JOB']
]

print(result)


# ------------------------------------------------------------
# Example 2: Using NumPy where()
# ------------------------------------------------------------

import numpy as np

filtered_values = np.where(
    (dataFrame['Salary'] >= 100000) &
    (dataFrame['Age'] < 40) &
    (dataFrame['JOB'].str.startswith('D'))
)

print(filtered_values)

print(dataFrame.loc[filtered_values])


# ------------------------------------------------------------
# Example 3: Using query()
# ------------------------------------------------------------

result = dataFrame.query(
    'Salary <= 100000 & Age < 40 & JOB.str.startswith("C").values'
)

print(result)


# ------------------------------------------------------------
# Example 4: Using Boolean Indexing
# ------------------------------------------------------------

result = dataFrame[
    (dataFrame['Salary'] >= 100000) &
    (dataFrame['Age'] < 40) &
    (dataFrame['JOB'].str.startswith('P'))
][['Name', 'Age', 'Salary']]

print(result)


# ------------------------------------------------------------
# Example 5: Using eval()
# ------------------------------------------------------------

result = dataFrame[
    dataFrame.eval(
        "Salary <= 100000 & (Age < 40) & JOB.str.startswith('A').values"
    )
]

print(result)


# ============================================================
# 35. CONCATENATING DATAFRAMES USING concat()
# ============================================================

# These examples use existing DataFrames named df and df1.


# ------------------------------------------------------------
# Concatenating DataFrames Vertically
# ------------------------------------------------------------

frames = [df, df1]

res1 = pd.concat(frames)


# ------------------------------------------------------------
# Concatenating Horizontally with Inner Join
# ------------------------------------------------------------

res = pd.concat(
    [df, df1],
    axis=1,
    join='inner'
)


# ------------------------------------------------------------
# Concatenating Horizontally
# ------------------------------------------------------------

res = pd.concat(
    [df, df1],
    axis=1
)


# ------------------------------------------------------------
# Concatenating with ignore_index=True
# ------------------------------------------------------------

res = pd.concat(
    [df, df1],
    ignore_index=True
)


# ------------------------------------------------------------
# Concatenating with Keys
# ------------------------------------------------------------

frames = [df, df1]

res = pd.concat(
    frames,
    keys=['x', 'y']
)


# ------------------------------------------------------------
# Adding a Series to a DataFrame
# ------------------------------------------------------------

s1 = pd.Series(
    [1000, 2000, 3000, 4000],
    name='Salary'
)

res = pd.concat(
    [df, s1],
    axis=1
)


# ============================================================
# 36. MERGING DATAFRAMES USING merge()
# ============================================================

# These examples use existing DataFrames named df and df1.


# ------------------------------------------------------------
# Merging Using a Single Key
# ------------------------------------------------------------

res = pd.merge(
    df,
    df1,
    on='key'
)


# ------------------------------------------------------------
# Merging Using Multiple Keys
# ------------------------------------------------------------

res = pd.merge(
    df,
    df1,
    on=['key', 'key1']
)


# ------------------------------------------------------------
# Left Merge
# ------------------------------------------------------------

res = pd.merge(
    df,
    df1,
    how='left',
    on=['key', 'key1']
)


# ============================================================
# 37. JOINING DATAFRAMES USING join()
# ============================================================

# These examples use existing DataFrames named df and df1.


# ------------------------------------------------------------
# Basic Join
# ------------------------------------------------------------

res = df.join(df1)


# ------------------------------------------------------------
# Outer Join
# ------------------------------------------------------------

res1 = df.join(
    df1,
    how='outer'
)


# ------------------------------------------------------------
# Joining Using a Specific Column
# ------------------------------------------------------------

res2 = df.join(
    df1,
    on='Key'
)


# ------------------------------------------------------------
# Creating a DataFrame with a Named Index
# ------------------------------------------------------------

df = pd.DataFrame(
    data1,
    index=pd.Index(
        ['K0', 'K1', 'K2'],
        name='key'
    )
)


# ------------------------------------------------------------
# Inner Join
# ------------------------------------------------------------

result = df.join(
    df1,
    how='inner'
)


# ============================================================
# 38. SORTING DATAFRAMES
# ============================================================

# ------------------------------------------------------------
# Sorting by a Column in Ascending Order
# ------------------------------------------------------------

sorted_df = df.sort_values(by='Age')


# ------------------------------------------------------------
# Sorting by a Column in Descending Order
# ------------------------------------------------------------

sorted_df = df.sort_values(
    by='Age',
    ascending=False
)


# ------------------------------------------------------------
# Sorting by Multiple Columns
# ------------------------------------------------------------

sorted_df = df.sort_values(
    by=['Age', 'Score']
)


# ------------------------------------------------------------
# Sorting with NaN Values at the Beginning
# ------------------------------------------------------------

sorted_df = df_nan.sort_values(
    by='Age',
    na_position='first'
)


# ------------------------------------------------------------
# Sorting by Index
# ------------------------------------------------------------

df_sorted = df.sort_index()


# ------------------------------------------------------------
# Sorting Index in Descending Order
# ------------------------------------------------------------

df_sorted = df.sort_index(
    ascending=False
)


# ------------------------------------------------------------
# Sorting Using mergesort
# ------------------------------------------------------------

sorted_df = df.sort_values(
    by='Age',
    kind='mergesort'
)


# ------------------------------------------------------------
# Sorting Strings Without Considering Case
# ------------------------------------------------------------

sorted_df = df.sort_values(
    by='Name',
    key=lambda col: col.str.lower()
)


# ============================================================
# 39. CREATING A PIVOT TABLE USING pivot_table()
# ============================================================

import pandas as pd

df = pd.DataFrame({
    'Product': [
        'Carrots',
        'Broccoli',
        'Banana',
        'Banana',
        'Beans',
        'Orange',
        'Broccoli',
        'Banana'
    ],
    'Category': [
        'Vegetable',
        'Vegetable',
        'Fruit',
        'Fruit',
        'Vegetable',
        'Fruit',
        'Vegetable',
        'Fruit'
    ],
    'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
    'Amount': [270, 239, 617, 384, 626, 610, 62, 90]
})


# ------------------------------------------------------------
# Example 1: Pivot Table by Product
# ------------------------------------------------------------

pivot = df.pivot_table(
    index=['Product'],
    values=['Amount'],
    aggfunc='sum'
)


# ------------------------------------------------------------
# Example 2: Pivot Table by Category
# ------------------------------------------------------------

pivot = df.pivot_table(
    index=['Category'],
    values=['Amount'],
    aggfunc='sum'
)


# ------------------------------------------------------------
# Example 3: Pivot Table by Product and Category
# ------------------------------------------------------------

pivot = df.pivot_table(
    index=['Product', 'Category'],
    values=['Amount'],
    aggfunc='sum'
)


# ------------------------------------------------------------
# Example 4: Multiple Aggregate Functions by Category
# ------------------------------------------------------------

pivot = df.pivot_table(
    index=['Category'],
    values=['Amount'],
    aggfunc={'median', 'mean', 'min'}
)


# ------------------------------------------------------------
# Example 5: Multiple Aggregate Functions by Product
# ------------------------------------------------------------

pivot = df.pivot_table(
    index=['Product'],
    values=['Amount'],
    aggfunc={'median', 'mean', 'min'}
)