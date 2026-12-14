
from security import validate_user_input, validate_tool_call

# User input tests
questions = [
    "How many annual leaves are available?",
    "",
    "   ",
    "A" * 1100
]

print("USER INPUT TESTS")

for question in questions:
    print(validate_user_input(question))


# Tool permission tests
print("\nTOOL PERMISSION TESTS")

tests = [
    ("calculator", {"expression": "2500 * 12"}),
    ("analyze_sales", {}),
    ("search_company_document", {"query": "annual leaves"}),
    ("delete_files", {}),
    ("calculator", {"code": "import os"}),
    ("analyze_sales", {"file_path": "secret.txt"})
]

for name, arguments in tests:
    print(name, ":", validate_tool_call(name, arguments))
