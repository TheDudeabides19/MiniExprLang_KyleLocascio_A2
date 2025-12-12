import math
from errors import EvaluationError
from ast_nodes import NumberNode, BinaryOpNode, UnaryOpNode


class Evaluator:
    def evaluate(self, node):
        if isinstance(node, NumberNode):
            return node.value

        if isinstance(node, UnaryOpNode):
            value = self.evaluate(node.node)
            if node.op == "+":
                return value
            if node.op == "-":
                return -value
            raise EvaluationError(f"Unknown unary operator: {node.op}")

        if isinstance(node, BinaryOpNode):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            if node.op == "+":
                return left + right
            if node.op == "-":
                return left - right
            if node.op == "*":
                return left * right
            if node.op == "/":
                if right == 0:
                    raise EvaluationError("Division by zero")
                return left / right
            if node.op == "%":
                return left % right
            if node.op == "^":
                return math.pow(left, right)

            raise EvaluationError(f"Unknown binary operator: {node.op}")

        raise EvaluationError("Invalid AST node")
