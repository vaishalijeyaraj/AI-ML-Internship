from tools.calculator import calculator
from tools.company_search import company_search
from tools.data_analyzer import data_analyzer
from tools.database_tool import database_tool
from tools.date_tool import date_tool
from tools.email_tool import email_tool
from tools.file_reader import file_reader
from tools.weather_tool import weather_tool
from tools.web_search import web_search

# Each tool = the Python function + the description Groq reads
TOOLS = {
    "calculator": {
        "function": calculator,
        "schema": {
            "type": "function",
            "function": {
                "name": "calculator",
                "description": "Does exact arithmetic. Use it for any calculation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "Maths expression, e.g. 0.18 * 4500",
                        }
                    },
                    "required": ["expression"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "date_tool": {
        "function": date_tool,
        "schema": {
            "type": "function",
            "function": {
                "name": "date_tool",
                "description": (
                    "Gets today's date, counts days between dates, or adds days. "
                    "Use it for any question about dates."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "operation": {
                            "type": "string",
                            "enum": ["today", "days_between", "add_days"],
                        },
                        "start_date": {
                            "type": "string",
                            "description": "YYYY-MM-DD. Leave out to mean today.",
                        },
                        "end_date": {"type": "string", "description": "YYYY-MM-DD"},
                        "days": {"type": "integer", "description": "Days to add"},
                    },
                    "required": ["operation"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "file_reader": {
        "function": file_reader,
        "schema": {
            "type": "function",
            "function": {
                "name": "file_reader",
                "description": (
                    "Reads txt, md, csv and PDF files in the data folder. "
                    "Use it to show or summarise a file. "
                    "For totals, averages or comparisons on a CSV, use data_analyzer instead. "
                    "If the text is marked as cut off, say only part was read."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_name": {
                            "type": "string",
                            "description": "File name only, e.g. notes.txt",
                        }
                    },
                    "required": ["file_name"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "data_analyzer": {
        "function": data_analyzer,
        "schema": {
            "type": "function",
            "function": {
                "name": "data_analyzer",
                "description": (
                    "Calculates statistics from a CSV file in the data folder. "
                    "Use it instead of file_reader for totals, averages, "
                    "minimum, maximum or comparing groups. "
                    "Use describe first if you do not know the column names. "
                    "If it returns an error, report it; do not work out the numbers yourself. "
                    "If truncated is true, say that only the top groups are shown."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_name": {"type": "string", "description": "e.g. sales.csv"},
                        "operation": {
                            "type": "string",
                            "enum": ["describe", "sum", "average", "min", "max", "group_sum"],
                        },
                        "column": {"type": "string", "description": "Number column"},
                        "group_by": {"type": "string", "description": "Only for group_sum"},
                    },
                    "required": ["file_name", "operation"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "database_tool": {
        "function": database_tool,
        "schema": {
            "type": "function",
            "function": {
                "name": "database_tool",
                "description": (
                    "Looks up customer orders in the company database. "
                    "Use it for questions about customers or their orders."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "operation": {
                            "type": "string",
                            "enum": ["customer_orders", "customer_total", "top_customers"],
                        },
                        "customer_id": {
                            "type": "integer",
                            "description": "Not needed for top_customers",
                        },
                    },
                    "required": ["operation"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "weather_tool": {
        "function": weather_tool,
        "schema": {
            "type": "function",
            "function": {
                "name": "weather_tool",
                "description": (
                    "Gets current weather and the rain chance for today and tomorrow. "
                    "Use it for any weather question about a city."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string", "description": "City name, e.g. Coimbatore"}
                    },
                    "required": ["city"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "web_search": {
        "function": web_search,
        "schema": {
            "type": "function",
            "function": {
                "name": "web_search",
                "description": (
                    "Searches the internet. Use it for news and recent information. "
                    "Not for weather, company data or local files. "
                    "For latest or recent news, set time_range. "
                    "Cite each fact with the link of the result it came from. "
                    "Say when a publish date is unknown."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"},
                        "time_range": {"type": "string", "enum": ["day", "week", "month", "year"]},
                    },
                    "required": ["query"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "email_tool": {
        "function": email_tool,
        "schema": {
            "type": "function",
            "function": {
                "name": "email_tool",
                "description": (
                    "Saves an email draft. It cannot send. "
                    "Use it only when the user asks for an email. "
                    "Never invent a recipient address; ask the user for it."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "recipient": {"type": "string", "description": "Address given by the user"},
                        "subject": {"type": "string"},
                        "body": {"type": "string"},
                    },
                    "required": ["recipient", "subject", "body"],
                    "additionalProperties": False,
                },
            },
        },
    },
    "company_search": {
        "function": company_search,
        "schema": {
            "type": "function",
            "function": {
                "name": "company_search",
                "description": (
                    "Searches company policies and FAQs (leave, work from home, internship). "
                    "Use it for any question about company rules, not web_search. "
                    "Answer only from the passages and name the source file."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {"query": {"type": "string", "description": "Key words"}},
                    "required": ["query"],
                    "additionalProperties": False,
                },
            },
        },
    },
}