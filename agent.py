
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import calculator
from csv_tool import analyze_sales

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


# 1. Define tools for Gemini

calculator_declaration = {
    "name": "calculator",
    "description": "Perform mathematical calculations.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "expression": {
                "type": "STRING",
                "description": "Mathematical expression, e.g. 2500 * 12"
            }
        },
        "required": ["expression"]
    }
}

csv_declaration = {
    "name": "analyze_sales",
    "description": (
        "Analyze the sales.csv file. "
        "Use this tool for total revenue, highest revenue product, "
        "lowest sales month, and average sales questions."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {}
    }
}


# 2. Register both tools

agent_tools = [
    types.Tool(
        function_declarations=[
            types.FunctionDeclaration(**calculator_declaration),
            types.FunctionDeclaration(**csv_declaration)
        ]
    )
]


# 3. Execute selected tool

def execute_tool(function_name, arguments):

    if function_name == "calculator":

        return calculator(arguments["expression"])

    elif function_name == "analyze_sales":

        return analyze_sales("sales.csv")

    else:

        return "Unknown tool requested."


# 4. AI Agent

def ask_agent(question):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            tools=agent_tools,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )

    # Check Gemini's function call
    candidate = response.candidates[0]
    function_calls = [
        part.function_call
        for part in candidate.content.parts
        if part.function_call
    ]

    if not function_calls:
        return response.text

    # Execute the first selected tool
    function_call = function_calls[0]

    function_name = function_call.name
    arguments = dict(function_call.args)

    print("Tool selected:", function_name)
    print("Arguments:", arguments)

    result = execute_tool(function_name, arguments)

    print("Tool Result:", result)

    # Send result back to Gemini
    final_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=question)
                ]
            ),
            candidate.content,
            types.Content(
                role="user",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"result": result}
                    )
                ]
            )
        ],
        config=types.GenerateContentConfig(
            tools=agent_tools
        )
    )

    return final_response.text
