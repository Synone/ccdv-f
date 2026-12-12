from anthropic import Anthropic
import os
from dotenv import load_dotenv, find_dotenv
load_dotenv()
print(find_dotenv())            # path of the .env it found; '' means none found
print(load_dotenv())            # True = loaded something
client = Anthropic(api_key=os.getenv("ANTRHOPIC_API_KEY"))

print(os.getenv("ANTRHOPIC_API_KEY")) 
message = client.messages.create(
  model='claude-haiku-4-5', 
  max_tokens=200,
  messages = [
    {
      'role':'user',
      'content': 'What is an API key? One senetence.'
    }
  ]
)

print(message.content[0].text)
print("Stop reason: ", message.stop_reason)
print("Usage: ", message.usage.input_tokens, "input tokens,", message.usage.output_tokens, "output tokens,")
