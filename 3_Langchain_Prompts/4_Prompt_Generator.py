from langchain_core.prompts import PromptTemplate
from langchain_core.load import dumps

prompt_template = PromptTemplate(
    template = '''You are an general purpose assistent. You have to assist the students to learn the topic below in simple words with good explanation in the following mood in the given lines.
The topic is {topic_name}. The mood of explanation is {mood}. Explain it in {lines} lines.''',
    input_variables = ['topic_name', 'mood', 'lines'],
    validate_template=True
)

json_output_prompt = dumps(prompt_template, pretty=True)

with open('saved_dynamic_prompt.json', 'w') as f:
    f.write(json_output_prompt)
    
print('Successfully writed the prompt in json file')