from tools.date_tool import date_tool

print(date_tool("today"))
print(date_tool("days_between", "2026-12-14", "2026-12-31"))
print(date_tool("add_days", "2026-12-14", days=30))
print(date_tool("days_between", end_date="31-12-2026"))
print(date_tool("add_days", days="ten"))
