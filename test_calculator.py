
from tools import calculator

test_cases = [
    "2500 * 12",
    "100 / 5",
    "10 ** 2",
    "50 + 25 - 10",
    "10 / 0",
    "import os",
    "2 ** 100"
]

for expression in test_cases:
    print(expression, "=", calculator(expression))
