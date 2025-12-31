from mem0 import Memory
import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

OPEN_API_KEY = os.getenv("OPENAI_API_KEY")
config = {
  "version": "v1.1",
  "embedder": {
    "provider": "openai",
    "config": {"api_key": OPEN_API_KEY, "model": "text-embedding-3-small"}
  },
  "llm":{
    "provider": "openai",
    "config": {"api_key": OPEN_API_KEY, "model": "gpt-4.1"}
  },
  "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333
        }
  },
}

memory_client = Memory.from_config(config)

while True:
  user_query = input("> ")

  search_memory = memory_client.search(query=user_query)
  response = client.chat.completions.create(
    model = "gpt-4.1-mini",
    messages = [
      {"role": "user", "content": user_query},
    ]
    
  )

  ai_response = response.choices[0].message.content

  print("AI: " ,ai_response)
  memory_client.add(
    user_id = "Samagra Pathak",
    messages = [
      {"role": "user", "content": user_query},
      {"role": "assistant", "content": ai_response},
    ]
  )

  print("Memory has been saved")