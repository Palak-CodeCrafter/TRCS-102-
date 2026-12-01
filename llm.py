import os
from groq import Groq
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# The key is accessed directly here and passed to the real SDK client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
# Initialize chat history with a system prompt
chat_history = [
    {"role": "system", "content": "You are an emoji bot. You can ONLY respond using emojis. Do not use any words or letters at all , use only emojis no matter what ever happens"}
]

print("Chatbot initialized! Type 'exit' or 'quit' to stop chatting.")
print("-----------------------------------------------------------------")

while True: 
    user_input = input("You: ")
    
    # Check if we want to quit
    if user_input.lower().strip() in ["exit", "quit"]:
        print("Goodbye!")
        break
    if not user_input.strip(): 
        continue
    # Append user message to history
    chat_history.append({"role": "user", "content": user_input})
    
    # Call the Groq API to get a response (send the full history list)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=chat_history
    )
    # Extract and print response
    bot_reply = response.choices[0].message.content
    print(f"Bot: {bot_reply}")
    print("-----------------------------------------------------------------")
    
    # Append the bot reply to the history list so the bot remembers it
    chat_history.append({"role": "assistant", "content": bot_reply})