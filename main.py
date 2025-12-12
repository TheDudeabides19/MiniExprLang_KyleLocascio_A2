from lexer import Lexer
from parser import Parser
from evaluator import Evaluator


def run_expression(expr: str):
    tokens = Lexer(expr).get_tokens()
    tree = Parser(tokens).parse()
    return Evaluator().evaluate(tree)


def repl():
    print("MiniExprLang A2 - type an expression, or 'quit' to exit.")
    while True:
        expr = input("expr> ").strip()
        if expr.lower() in ("quit", "exit"):
            break
        if not expr:
            continue
        try:
            result = run_expression(expr)
            print(result)
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    repl()

