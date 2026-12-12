from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # 1 reads OPENAI_API_KEY from .env
client = OpenAI()

question = "what is today's date?"
response = client.chat.completions.create(
    model="gpt-4o-mini",  # 2 which OpenAI model
    messages=[{"role": "user", "content": question}],  # 3
)
print(response.choices[0].message.content)  # 4
