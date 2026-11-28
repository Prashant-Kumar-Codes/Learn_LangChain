from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embed_model = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

corpus = 'The Google Gemini Embedding API generates high-quality embeddings for text, images, video, audio, and documents, enabling semantic search, classification, clustering, and cross-modal retrieval.'

documents =  ['Hello this is me', 'What up bro.', 'Lets beat it.']

vector_output = embed_model.embed_query(corpus)
doc_vec_output = embed_model.embed_documents(documents)

print(vector_output)
print(len(vector_output))
print(type(vector_output))

print('+|='*10)


print(doc_vec_output)
print(len(doc_vec_output))
print(len(doc_vec_output[0]), len(doc_vec_output[1]), len(doc_vec_output[2]))
print(type(doc_vec_output))