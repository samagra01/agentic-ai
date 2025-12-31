from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI();



response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[
    {"role": "user", "content": "Hey There!"}
  ]
)
print(response)
print("Hello World")