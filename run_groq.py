import os
from groq import Groq
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# The key is accessed directly here and passed to the real SDK client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "system", "content": "You are a therapist"},
        {"role": "user", "content": "i had a really bad day , and i m feeling depressed ?"}]
)
print(response.choices[0].message.content)
