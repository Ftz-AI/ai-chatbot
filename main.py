from dotenv import load_dotenv
from google import genai
from google.genai import types  

load_dotenv()
client = genai.Client()


system_prompt = (
    "You are a smart, friendly, and clear AI mentor. "
    "Give practical, well-structured answers in the same language the user asks in."
)

# for the history of the chat, we can create a chat object
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
    ),
)

print("Chat started! Type 'clear' to reset chat or 'exit' to quit:\n")

while True:
    question = input("you: ").strip()

    if question.lower() == "exit":
        print("Bot: Goodbye! Let's talk again.")
        break

    if not question:
        continue

    
    if question.lower() == "clear":
        chat = client.chats.create(
            model="gemini-3.5-flash-lite",
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
            ),
        )
        print("Bot: Chat history cleared. Starting fresh!\n")
        continue

    
    try:
        response = chat.send_message(question)
        print(f"\nBot: {response.text}\n")
    except Exception as e:
        print(f"\nBot: Something went wrong while getting a reply ({e}). Please try again.\n")
    
 