import os
import sys

# Allow importing from ../src
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src")
sys.path.insert(0, SRC)

from lexer import Lexer
from parser import Parser
from evaluator import Evaluator


def run_expression(expr: str):
    tokens = Lexer(expr).get_tokens()
    tree = Parser(tokens).parse()
    return Evaluator().evaluate(tree)


def run_valid_tests(path: str):
    print("Running valid tests...")
    passed = 0
    failed = 0

    with open(path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                print(f"[VALID:{line_num}] Bad format (missing '='): {line}")
                failed += 1
                continue

            expr, expected_str = line.split("=", 1)
            expr = expr.strip()
            expected_str = expected_str.strip()

            try:
                expected = float(expected_str) if "." in expected_str else int(expected_str)
                actual = run_expression(expr)

                # compare with tolerance for floats
                if isinstance(expected, float) or isinstance(actual, float):
                    ok = abs(actual - expected) < 1e-9
                else:
                    ok = actual == expected

                if ok:
                    print(f"[PASS] {expr} = {actual}")
                    passed += 1
                else:
                    print(f"[FAIL] {expr} expected {expected} but got {actual}")
                    failed += 1

            except Exception as e:
                print(f"[FAIL] {expr} raised error: {e}")
                failed += 1

    return passed, failed


def run_invalid_tests(path: str):
    print("\nRunning invalid tests...")
    passed = 0
    failed = 0

    with open(path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            expr = line.strip()
            if not expr or expr.startswith("#"):
                continue

            try:
                _ = run_expression(expr)
                print(f"[FAIL] Expected error but got a result for: {expr}")
                failed += 1
            except Exception as e:
                print(f"[PASS] {expr} raised error: {e}")
                passed += 1

    return passed, failed


if __name__ == "__main__":
    valid_path = os.path.join(HERE, "test_valid.txt")
    invalid_path = os.path.join(HERE, "test_invalid.txt")

    v_pass, v_fail = run_valid_tests(valid_path)
    i_pass, i_fail = run_invalid_tests(invalid_path)

    print("\n==== SUMMARY ====")
    print(f"Valid:   {v_pass} passed, {v_fail} failed")
    print(f"Invalid: {i_pass} passed, {i_fail} failed")

    if v_fail == 0 and i_fail == 0:
        print("ALL TESTS PASSED ✅")
        raise SystemExit(0)
    else:
        print("Some tests failed ❌")
        raise SystemExit(1)
