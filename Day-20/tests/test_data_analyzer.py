from tools.data_analyzer import data_analyzer

print(data_analyzer("sales.csv", "describe"))
print(data_analyzer("sales.csv", "sum", "revenue"))
print(data_analyzer("sales.csv", "average", "revenue"))
print(data_analyzer("sales.csv", "group_sum", "revenue", "product"))
print(data_analyzer("sales.csv", "sum", "profit"))
print(data_analyzer("missing.csv", "sum", "revenue"))
