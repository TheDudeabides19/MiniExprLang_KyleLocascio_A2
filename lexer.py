from dataclasses import dataclass
from errors import LexerError


@dataclass
class Token:
    type: str
    value: object
    position: int


class Lexer:
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.current_char = text[0] if text else None

    def advance(self):
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def number(self) -> Token:
        start_pos = self.pos
        num_str = ""
        dot_count = 0

        while self.current_char is not None and (
            self.current_char.isdigit() or self.current_char == "."
        ):
            if self.current_char == ".":
                dot_count += 1
                if dot_count > 1:
                    raise LexerError(f"Invalid number at position {self.pos}")
            num_str += self.current_char
            self.advance()

        value = float(num_str) if "." in num_str else int(num_str)
        return Token("NUMBER", value, start_pos)

    def get_tokens(self):
        tokens = []

        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char.isdigit():
                tokens.append(self.number())
                continue

            if self.current_char in "+-*/^%()":
                tokens.append(
                    Token(self.current_char, self.current_char, self.pos)
                )
                self.advance()
                continue

            raise LexerError(
                f"Illegal character '{self.current_char}' at position {self.pos}"
            )

        tokens.append(Token("EOF", None, self.pos))
        return tokens
