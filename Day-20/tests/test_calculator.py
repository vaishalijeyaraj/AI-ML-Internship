from tools.calculator import calculator

for text in ["25 * 48", "0.18 * 4500", "(10 + 5) / 3", "10 / 0",
             "25 *", "__import__('os')", "9 ** 9999"]:
    print(f"{text!r:20} -> {calculator(text)}")
