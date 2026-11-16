from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

print('User:')
topic_name = input("Enter topic name: ")
mood = input('Enter mood of explanation: ')
lines = int(input('Lines of explanation required: '))

prompt_template = PromptTemplate(
    template = '''You are an general purpose assistent. You have to assist the students to learn the topic below in simple words with good explanation in the following mood in the given lines.
The topic is {topic_name}. The mood of explanation is {mood}. Explain it in {lines} lines.''',
    input_variables = ['topic_name', 'mood', 'lines'],
    validate_template=True
)

dynamic_prompt = prompt_template.invoke({
    'topic_name': topic_name,
    'mood': mood,
    'lines': lines
})

print(f'\nPrompt to the AI: {dynamic_prompt}\n')

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
ai_output = model.invoke(dynamic_prompt)

print(f'\nAI: {ai_output.content}')