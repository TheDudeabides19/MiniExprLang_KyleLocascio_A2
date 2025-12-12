from errors import ParserError
from ast_nodes import NumberNode, BinaryOpNode, UnaryOpNode


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current = tokens[0]

    def eat(self, token_type):
        if self.current.type == token_type:
            self.pos += 1
            self.current = self.tokens[self.pos]
        else:
            raise ParserError(
                f"Expected {token_type}, got {self.current.type} at position {self.current.position}"
            )

    def parse(self):
        node = self.expression()
        if self.current.type != "EOF":
            raise ParserError(f"Unexpected token {self.current.type} at position {self.current.position}")
        return node

    # <expression> ::= <term> { ("+" | "-") <term> }
    def expression(self):
        node = self.term()
        while self.current.type in ("+", "-"):
            op = self.current.type
            self.eat(op)
            node = BinaryOpNode(node, op, self.term())
        return node

    # <term> ::= <power> { ("*" | "/" | "%") <power> }
    def term(self):
        node = self.power()
        while self.current.type in ("*", "/", "%"):
            op = self.current.type
            self.eat(op)
            node = BinaryOpNode(node, op, self.power())
        return node

    # <power> ::= <unary> [ "^" <power> ]   (right-associative)
    def power(self):
        node = self.unary()
        if self.current.type == "^":
            self.eat("^")
            node = BinaryOpNode(node, "^", self.power())
        return node

    # <unary> ::= ("+" | "-") <unary> | <primary>
    def unary(self):
        if self.current.type in ("+", "-"):
            op = self.current.type
            self.eat(op)
            return UnaryOpNode(op, self.unary())
        return self.primary()

    # <primary> ::= NUMBER | "(" <expression> ")"
    def primary(self):
        if self.current.type == "NUMBER":
            value = self.current.value
            self.eat("NUMBER")
            return NumberNode(value)

        if self.current.type == "(":
            self.eat("(")
            node = self.expression()
            self.eat(")")
            return node

        raise ParserError(f"Unexpected token {self.current.type} at position {self.current.position}")
