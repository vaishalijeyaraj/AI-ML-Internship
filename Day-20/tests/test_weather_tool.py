from tools.weather_tool import weather_tool

for city in ["Coimbatore", "Qwxzzyville", ""]:
    print(f"{city!r:15} -> {weather_tool(city)}")
