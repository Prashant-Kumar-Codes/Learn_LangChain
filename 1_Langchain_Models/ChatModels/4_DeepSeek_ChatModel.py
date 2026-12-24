import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

model = ChatOpenAI(
    model="deepseek-chat",  # or "deepseek-reasoner" for DeepSeek-R1
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

result = model.invoke("What is the best way to learn LangChain?")

print("Full Response:\n", result)
print("\nContent Only:\n", result.content)