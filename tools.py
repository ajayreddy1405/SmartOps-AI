
import ast
import operator


# Only these mathematical operations are allowed
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_calculate(node):

    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool):
            raise ValueError("Invalid number")

        if isinstance(node.value, (int, float)):
            return node.value

        raise ValueError("Only numbers are allowed")

    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)

        if operator_type not in OPERATORS:
            raise ValueError("Operation not allowed")

        left = safe_calculate(node.left)
        right = safe_calculate(node.right)

        if operator_type is ast.Pow and abs(right) > 10:
            raise ValueError("Exponent too large")

        result = OPERATORS[operator_type](left, right)

        if abs(result) > 1_000_000_000_000:
            raise ValueError("Result too large")

        return result

    if isinstance(node, ast.UnaryOp):
        operator_type = type(node.op)

        if operator_type not in UNARY_OPERATORS:
            raise ValueError("Operation not allowed")

        return UNARY_OPERATORS[operator_type](
            safe_calculate(node.operand)
        )

    raise ValueError("Invalid expression")


def calculator(expression):

    try:
        if not isinstance(expression, str) or not expression.strip():
            return "Invalid mathematical expression."

        if len(expression) > 100:
            return "Expression is too long."

        tree = ast.parse(expression, mode="eval")

        result = safe_calculate(tree.body)

        return result

    except ZeroDivisionError:
        return "Cannot divide by zero."

    except Exception:
        return "Invalid mathematical expression."
