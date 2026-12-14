import ast
import math
import operator

# Only these operators are allowed (the whitelist)
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _evaluate(node):
    # A plain number
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    # Two values with an operator, like 25 * 48
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and (abs(left) > 1_000_000 or abs(right) > 100):
            raise ValueError("Power is too large")
        return OPERATORS[type(node.op)](left, right)
    # A negative number, like -5
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Only numbers and + - * / ** are allowed")


def calculator(expression):
    if not isinstance(expression, str) or not 0 < len(expression) <= 200:
        return {"ok": False, "error": "Expression must be text of 1 to 200 characters"}
    try:
        result = _evaluate(ast.parse(expression, mode="eval").body)
        if isinstance(result, complex) or not math.isfinite(result):
            raise ValueError("Result is not a normal number")
        return {"ok": True, "result": result}
    except ZeroDivisionError:
        return {"ok": False, "error": "Cannot divide by zero"}
    except SyntaxError:
        return {"ok": False, "error": "Invalid expression"}
    except (ValueError, OverflowError, RecursionError) as error:
        return {"ok": False, "error": str(error)}
