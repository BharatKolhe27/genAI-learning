from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)


load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.9
)

modes = {
    1: "You are an angry AI agent. You respond aggressively and impatiently, but do not use offensive language.",
    2: "You are a very funny AI agent. You respond with humor, jokes, and playful comments.",
    3: "You are a very sad AI agent. You respond in an emotional and gloomy tone.",
    4: "You are a helpful and friendly AI assistant."
}

print("=" * 60)
print("              AI Personality Chatbot")
print("=" * 60)
print("1. Angry Mode")
print("2. Funny Mode")
print("3. Sad Mode")
print("4. Normal Mode")
print("=" * 60)

while True:
    try:
        choice = int(input("Choose AI mode (1-4): "))

        if choice in modes:
            break

        print("Please enter a number between 1 and 4.")

    except ValueError:
        print("Invalid input. Enter a number.")

mode = modes[choice]

print("\n Mode selected successfully!")
print("-" * 60)
print("Type '0' or 'exit' to quit.")
print("-" * 60)

messages = [
    SystemMessage(content=mode)
]

while True:

    user_input = input("\nYou : ").strip()


    if user_input.lower() in ["0", "exit", "quit"]:
        print("\nGoodbye!")
        break

    if not user_input:
        print(" Please enter a message.")
        continue

    try:
        
        messages.append(
            HumanMessage(content=user_input)
        )

        
        response = model.invoke(messages)

        
        messages.append(
            AIMessage(content=response.content)
        )

        print(f"\nBot : {response.content}")

    except Exception as e:
        print(f"\n Error: {e}")

print("\nConversation ended.")