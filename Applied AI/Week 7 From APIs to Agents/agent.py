import os
import json
import re
import time
import requests
import subprocess
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
FREE_MODEL= "openrouter/free"
TOOL_MODEL= "openrouter/free"

response = client.chat.completions.create(
    model=FREE_MODEL,
    messages=[{ "role": "user", "content": "What is 2 + 2? Answer in one word." }],
    temperature=0.0,
    max_tokens=100,
)

print("Response:", response.choices[0].message.content)
print(f"Tokens - in: {response.usage.prompt_tokens}, out: {response.usage.completion_tokens} ")
print(f"Model used: {response.model}")