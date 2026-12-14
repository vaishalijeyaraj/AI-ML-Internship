from tools.company_search import company_search

for query in ["How many sick leave days?", "work from home days",
              "internship certificate", "pet policy", ""]:
    print(repr(query), "->", company_search(query))
