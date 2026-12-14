
from agent import ask_agent

questions = [
    "Calculate 2500 multiplied by 12",
    "Which product generated the highest revenue?",
    "What is the total revenue?",
    "Which month had the lowest sales?"
]

for question in questions:

    print("\nUser:", question)

    answer = ask_agent(question)

    print("Agent:", answer)
    print("-" * 50)
