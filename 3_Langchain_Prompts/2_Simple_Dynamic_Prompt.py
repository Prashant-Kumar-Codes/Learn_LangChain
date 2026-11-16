from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

topic = input("Enter topic name: ")
mood = input('Enter mood of explanation: ')
lines = int(input('Lines of explanation required: '))

prompt = f'''You are an general assistent. You have to assist the students to learn the topic below in simple words with good explanation in the following mood in the given lines.
The topic is {topic}. The mood of explanation is {mood}. Explain it in {lines} lines.
'''

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

output = model.invoke(prompt)
print(output.content)