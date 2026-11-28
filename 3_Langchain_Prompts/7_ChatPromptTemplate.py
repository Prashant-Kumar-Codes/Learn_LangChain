from langchain_core.prompts import ChatPromptTemplate
chat_template = ChatPromptTemplate([
    ('system', 'You are an expert of {domain} domain'),
    ('human', 'Explain me the topic {topic} in a {mood} mood in {lines} lines')
])

prompt = chat_template.invoke({'domain':'teaching', 'topic':'Pen', 'mood':'adventure', 'lines':10})

print(prompt)