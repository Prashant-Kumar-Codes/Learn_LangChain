from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='Ramikan-BR/Qwen2-0.5B-v31',
    task='text-generation'
)

model = ChatHuggingFace(llm=llm)

result = model.invoke('What is the best to learn Hugging Face working?')

print(result)

print(result.content)