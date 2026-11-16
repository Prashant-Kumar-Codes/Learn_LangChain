from langchain_core.prompts import PromptTemplate
from langchain_core.load import loads

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

print('User:')
topic_name = input("Enter topic name: ")
mood = input('Enter mood of explanation: ')
lines = int(input('Lines of explanation required: '))

with open('saved_dynamic_prompt.json') as f:
    json_prompt = f.read()

dynamic_reused_prompt = loads(json_prompt, allowed_objects=[PromptTemplate])

fromated_dynamic_reused_prompt = dynamic_reused_prompt.format(
    topic_name=topic_name,
    mood=mood,
    lines=lines
)

print(f'\nPrompt to the AI: {fromated_dynamic_reused_prompt}\n')

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
ai_output = model.invoke(fromated_dynamic_reused_prompt)

print(f'\nAI: {ai_output.content}')