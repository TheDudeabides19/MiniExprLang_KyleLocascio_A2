# Parsing Strategy (MiniExprLang A2)

This project implements a hand-written lexer and a recursive-descent parser for a small arithmetic expression language.

## Lexer
The lexer scans characters left-to-right and emits tokens:
- NUMBER (int or float)
- Operators: + - * / % ^
- Parentheses: ( )
- EOF

Whitespace is ignored. Invalid characters raise a LexerError with a position index.

## Parser
The parser is recursive descent and mirrors the BNF grammar. Precedence is encoded by having different parsing functions:

- expression(): handles + and -
- term(): handles * / %
- power(): handles ^ (right-associative)
- unary(): handles unary +/-
- primary(): handles NUMBER and parenthesized expressions

Right-associative exponentiation is implemented by parsing:
power := unary ["^" power]
so `2^3^2` parses as `2^(3^2)`.

## Error Handling
Syntax errors raise ParserError with the expected token, the actual token, and a character position.
Runtime errors (like division by zero) raise EvaluationError.
