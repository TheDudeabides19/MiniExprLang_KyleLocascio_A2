class ASTNode:
    pass


class NumberNode(ASTNode):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"NumberNode({self.value})"


class BinaryOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"BinaryOpNode({self.left}, '{self.op}', {self.right})"


class UnaryOpNode(ASTNode):
    def __init__(self, op, node):
        self.op = op
        self.node = node

    def __repr__(self):
        return f"UnaryOpNode('{self.op}', {self.node})"
