# MiniExprLang (A2) — Arithmetic Expression Language
**Name:** Kyle Locascio  
**Project:** Category A — A2: BNF Grammar for Mini-Language (Arithmetic Expressions)

## Overview
MiniExprLang is a small arithmetic expression language implemented in Python.  
It includes a hand-written lexer (tokenizer), a recursive-descent parser based on a BNF grammar, and an evaluator.

Supported features:
- Operators: `+  -  *  /  %  ^`
- Parentheses: `( )`
- Unary operators: `+x`, `-x`
- Integers and floating-point numbers
- Correct operator precedence and associativity
  - `^` is **right-associative** (e.g., `2^3^2 = 2^(3^2)`)

## Project Structure
