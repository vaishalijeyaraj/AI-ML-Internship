import pandas as pd
import numpy as np
import json
import requests
from pandas import json_normalize


# ==================================================
# 1. READING CSV FILES
# ==================================================

# Reading a CSV File
df = pd.read_csv("people.csv")
print(df)


# Reading Specific Columns Using usecols
df = pd.read_csv("people.csv", usecols=["First Name", "Email"])
print(df)


# Setting a Column as Index
df = pd.read_csv("people.csv", index_col="First Name")
print(df)


# Replacing Specific Values with NaN
df = pd.read_csv("people.csv", na_values=["N/A", "Unknown"])
print(df)


# Reading a CSV File with a Different Separator
df = pd.read_csv("sample.csv", sep="|")
print(df)


# Reading a CSV File with Multiple Separators
df = pd.read_csv("sample.csv", sep='[:, |_]', engine='python')


# Reading Only the First 3 Rows
df = pd.read_csv("people.csv", nrows=3)
print(df)


# Skipping Specific Rows
df = pd.read_csv("people.csv", skiprows=[4, 5])
print(df)


# Parsing a Column as Dates
df = pd.read_csv("people.csv", parse_dates=["Date of birth"])
print(df.info())


# Reading a CSV File from a URL
url = "https://media.geeksforgeeks.org/wp-content/uploads/20241121154629307916/people_data.csv"

df = pd.read_csv(url)
print(df)


# ==================================================
# 2. CREATING AND WRITING CSV FILES
# ==================================================

# Creating a DataFrame
nme = ["Aparna", "Pankaj", "Sudhir", "Geeku"]
deg = ["MBA", "BCA", "M.Tech", "MBA"]
scr = [90, 40, 80, 98]

data = {
    'Name': nme,
    'Degree': deg,
    'Score': scr
}

df = pd.DataFrame(data)
print(df)


# Writing a DataFrame to CSV
df.to_csv("file1.csv")


# Writing CSV Without Header and Index
df.to_csv("file2.csv", header=False, index=False)


# Reading CSV Without a Header
df = pd.read_csv("file2.csv", header=None)
print(df)


# Writing CSV Using Tab as Separator
users = {
    "Name": ["Amit", "Cody", "Drew"],
    "Age": [20, 21, 25]
}

df = pd.DataFrame(users)

df.to_csv("Users.csv", sep="\t", index=False)


# Reading a Tab-Separated File
new_df = pd.read_csv("Users.csv", sep="\t")
print(new_df)


# ==================================================
# 3. DIFFERENT PARAMETERS OF to_csv()
# ==================================================

# Creating a DataFrame
scores = {
    'Name': ['a', 'b', 'c', 'd'],
    'Score': [90, 80, 95, 20]
}

df = pd.DataFrame(scores)
print(df)


# Writing CSV with Default Index
df.to_csv("your_name.csv")


# Writing CSV Without Index
df.to_csv("your_name.csv", index=False)


# Writing Only Selected Columns
df.to_csv("your_name.csv", columns=['Name'])


# Writing CSV Without Header
df.to_csv("your_name.csv", header=False)


# Replacing NaN Values with a Custom String
df.to_csv("your_name.csv", na_rep='nothing')


# Writing CSV Using Tab as Separator
df.to_csv("your_name.csv", sep='\t')


# ==================================================
# 4. READING JSON FILES
# ==================================================

# Reading a JSON File
df = pd.read_json('data.json')
print(df.head())


# ==================================================
# 5. CONVERTING JSON DATA INTO A DATAFRAME
# ==================================================

# Using json_normalize()
data = {
    "One": {
        "0": 60,
        "1": 60,
        "2": 60,
        "3": 45,
        "4": 45,
        "5": 60
    },
    "Two": {
        "0": 110,
        "1": 117,
        "2": 103,
        "3": 109,
        "4": 117,
        "5": 102
    }
}

json_data = json.dumps(data)

df_normalize = pd.json_normalize(json.loads(json_data))
print(df_normalize)


# Creating a DataFrame Directly from Dictionary Data
data = {
    "One": {
        "0": 60,
        "1": 60,
        "2": 60,
        "3": 45,
        "4": 45,
        "5": 60
    },
    "Two": {
        "0": 110,
        "1": 117,
        "2": 103,
        "3": 109,
        "4": 117,
        "5": 102
    }
}

df = pd.DataFrame(data)
print(df)


# ==================================================
# 6. READING JSON USING PANDAS
# ==================================================

# Reading JSON File
df = pd.read_json("data.json")
print(df)


# ==================================================
# 7. CONVERTING DATAFRAME TO JSON
# ==================================================

# Creating a DataFrame
df = pd.DataFrame(
    [['a', 'b'], ['c', 'd']],
    index=['row 1', 'row 2'],
    columns=['col 1', 'col 2']
)

# JSON Output Using split Orientation
print(df.to_json(orient='split'))


# JSON Output Using index Orientation
print(df.to_json(orient='index'))


# ==================================================
# 8. READING JSON DATA FROM AN API
# ==================================================

# Fetching JSON Data Using Requests
url = 'https://jsonplaceholder.typicode.com/posts'

response = requests.get(url)

data = pd.json_normalize(response.json())

print(data.head())


# ==================================================
# 9. NORMALIZING NESTED JSON DATA
# ==================================================

# Reading JSON File
with open('/content/raw_nyc_phil.json') as f:
    d = json.load(f)

nycphil = json_normalize(d['programs'])

print(nycphil.head(3))


# ==================================================
# 10. WRITING AND READING JSON FILES
# ==================================================

# Creating a DataFrame
df = pd.DataFrame(
    [['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']],
    index=['row 1', 'row 2', 'row 3'],
    columns=['col 1', 'col 2', 'col 3']
)

# Writing DataFrame to JSON
df.to_json(
    'file.json',
    orient='split',
    compression='infer',
    index=True
)

# Reading JSON File
df = pd.read_json(
    'file.json',
    orient='split',
    compression='infer'
)

print(df)


# ==================================================
# 11. JSON WITH STUDENT/EMPLOYEE RECORDS
# ==================================================

df = pd.DataFrame(
    data=[
        ['15135', 'Alex', '25/4/2014'],
        ['23515', 'Bob', '26/8/2018'],
        ['31313', 'Martha', '18/1/2019'],
        ['55665', 'Alen', '5/5/2020'],
        ['63513', 'Maria', '9/12/2020']
    ],
    columns=['ID', 'NAME', 'DATE OF JOINING']
)

# Writing and Reading JSON
df.to_json('file1.json', orient='split', compression='infer')

df = pd.read_json(
    'file1.json',
    orient='split',
    compression='infer'
)

print(df)


# Writing JSON Using records Orientation
df.to_json('file.json', orient='records')


# ==================================================
# 12. READING EXCEL FILES
# ==================================================

# Reading an Excel File
df = pd.read_excel('students.xlsx')
print(df)


# Installing Excel Dependency
# Run this command separately in the terminal:
# pip install openpyxl


# Reading Multiple Sheets from an Excel File
file = 'students.xlsx'

sheet1 = pd.read_excel(file, sheet_name=0, index_col=0)

sheet2 = pd.read_excel(file, sheet_name=1, index_col=0)

newData = pd.concat([sheet1, sheet2])

print(newData)


# Calculating Total Marks
newData['Total Marks'] = (
    newData['English'] +
    newData['Maths'] +
    newData['Science']
)

print(newData['Total Marks'].head())


# Writing DataFrame to Excel
newData.to_excel('Output File.xlsx')


# Writing Excel Without Index
newData.to_excel('Output File.xlsx', index=False)


# ==================================================
# 13. READING TEXT FILES USING read_csv()
# ==================================================

# Reading a Text File
df = pd.read_csv("gfg.txt", sep=" ")
print(df)


# Reading Text File Without Header
df = pd.read_csv("gfg.txt", sep=" ", header=None)
print(df)


# Assigning Custom Column Names
df = pd.read_csv(
    "gfg.txt",
    sep=" ",
    header=None,
    names=["Team1", "Team2"]
)

print(df)


# ==================================================
# 14. OTHER METHODS TO READ TEXT FILES
# ==================================================

# Using read_table()
df = pd.read_table("gfg.txt", delimiter=" ")
print(df)


# Using read_fwf()
df = pd.read_fwf("gfg.txt")
print(df)


# ==================================================
# 15. CONVERTING TEXT FILES TO CSV
# ==================================================

# Reading a Text File and Converting to CSV
df1 = pd.read_csv("GeeksforGeeks.txt")

df1.to_csv("GeeksforGeeks.csv", index=False)


# Assigning Column Names and Converting to CSV
websites = pd.read_csv("GeeksforGeeks.txt", header=None)

websites.columns = ["Name", "Type", "Website"]

websites.to_csv("GeeksforGeeks.csv", index=False)


# Converting a Slash-Separated Text File to CSV
account = pd.read_csv("GeeksforGeeks.txt", delimiter="/")

account.to_csv("GeeksforGeeks.csv", index=False)