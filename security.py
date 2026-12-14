
# security.py

MAX_QUESTION_LENGTH = 1000

# Only these tools are permitted
ALLOWED_TOOLS = {
    "calculator",
    "analyze_sales",
    "search_company_document"
}


def validate_user_input(question):

    if not isinstance(question, str):
        return False, "Question must be text."

    question = question.strip()

    if not question:
        return False, "Please enter a question."

    if len(question) > MAX_QUESTION_LENGTH:
        return False, "Question is too long. Maximum 1000 characters."

    if "\x00" in question:
        return False, "Invalid input."

    return True, question


def validate_tool_call(tool_name, arguments):

    if tool_name not in ALLOWED_TOOLS:
        return False, "Tool is not permitted."

    if not isinstance(arguments, dict):
        return False, "Invalid tool arguments."

    if tool_name == "calculator":

        if set(arguments.keys()) != {"expression"}:
            return False, "Invalid calculator arguments."

        expression = arguments["expression"]

        if not isinstance(expression, str):
            return False, "Expression must be text."

        if not expression.strip() or len(expression) > 100:
            return False, "Invalid calculator expression."

    elif tool_name == "analyze_sales":

        if arguments:
            return False, "CSV tool does not accept arguments."

    elif tool_name == "search_company_document":

        if set(arguments.keys()) != {"query"}:
            return False, "Invalid document search arguments."

        query = arguments["query"]

        if not isinstance(query, str):
            return False, "Search query must be text."

        if not query.strip() or len(query) > 500:
            return False, "Invalid document search query."

    return True, "Tool call permitted."
