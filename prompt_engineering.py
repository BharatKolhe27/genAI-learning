from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

while True:

    print("\n1. System Prompt")
    print("2. Few Shot Learning")
    print("3. Chain of Thought")
    print("4. JSON Output")
    print("5. Hallucination Prevention")
    print("6. Prompt Template")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":

        role = input("Enter role (teacher/funny/angry): ")
        question = input("Ask: ")

        messages = [
            SystemMessage(content=f"You are a {role} AI assistant."),
            HumanMessage(content=question)
        ]

        response = model.invoke(messages)
        print(response.content)

    elif choice == "2":

        review = input("Enter review: ")

        prompt = f"""
Classify sentiment.

Review: "Amazing product" -> Positive
Review: "Worst thing ever" -> Negative
Review: "It's okay" -> Neutral

Review: "{review}" ->
"""

        response = model.invoke(prompt)
        print(response.content)

    elif choice == "3":

        question = input("Enter problem: ")

        prompt = f"""
Solve step by step.

Question:
{question}
"""

        response = model.invoke(prompt)
        print(response.content)

    elif choice == "4":

        text = input("Enter text: ")

        prompt = f"""
Return only JSON.

Schema:
{{
"name":"",
"age":0,
"skills":[]
}}

Text:
{text}
"""

        response = model.invoke(prompt)
        print(response.content)

    elif choice == "5":

        context = input("Context: ")
        question = input("Question: ")

        prompt = f"""
Answer only from the context.

If answer is not available reply exactly:
I don't have that information.

Context:
{context}

Question:
{question}
"""

        response = model.invoke(prompt)
        print(response.content)

    elif choice == "6":

        role = input("Role: ")
        question = input("Question: ")

        prompt = f"""
You are a {role}.

Answer this question:

{question}
"""

        response = model.invoke(prompt)
        print(response.content)

    elif choice == "0":
        break

    else:
        print("Invalid choice")