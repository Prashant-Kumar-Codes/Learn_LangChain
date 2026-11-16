from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

prompt = input("Enter your querie: ")

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

output = model.invoke(prompt)
print(output.content)