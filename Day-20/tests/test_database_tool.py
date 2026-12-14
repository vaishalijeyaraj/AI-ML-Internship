from tools.database_tool import database_tool

print(database_tool("customer_orders", 102))
print(database_tool("customer_total", 102))
print(database_tool("top_customers"))
print(database_tool("customer_orders", 999))
print(database_tool("customer_orders", "102 OR 1=1"))
print(database_tool("delete_orders", 102))
