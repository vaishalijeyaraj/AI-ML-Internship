from tools.email_tool import email_tool

print(email_tool("hr@example.com", "Leave request", "I would like leave on Friday."))
print(email_tool("hr", "Leave request", "Hello"))
print(email_tool("hr@example.com", "Hi\nBcc: x@y.com", "Hello"))
print(email_tool("hr@example.com", "Leave request", ""))
print(email_tool("hr@example.com", "Leave", "Leave on Friday, December 20, 2026."))
print(email_tool("hr@example.com", "Leave", "Leave on Friday, 18 December 2026."))
