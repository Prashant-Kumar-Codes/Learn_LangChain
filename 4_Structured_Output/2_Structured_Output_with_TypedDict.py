from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

# TypedDict schema
class Review(TypedDict):
    summary: str
    sentiment: str

sturctured_model = model.with_structured_output(Review)

sturctured_ouput = sturctured_model.invoke('''The Kaco Pure Gel Pens are revered for their smooth writing experience and quick-drying ink. Designed with a 0.7mm nib size, these pens ensure precision and clarity in every stroke. Whether you're jotting down notes or sketching diagrams, the ink flows evenly, enhancing your writing or drawing process. Each pen offers a remarkable 800 meters of writing length, making them durable companions for long study sessions or creative endeavors. The retractable mechanism protects the ink refill, ensuring longevity and preventing any accidental spills or drying out. Available in a pack of 10, these gel pens are a favorite among users for their comfort, reliability, and consistent performance.

Why Choose Kaco Pure Gel Pens?
Smooth and quick-drying ink for a seamless writing experience.
Durable and long-lasting with 800 meters of writing per pen.
Ergonomic design with a retractable mechanism for convenience.
Suitable for both professional and personal use.''')

print(sturctured_ouput)
print(type(sturctured_ouput))
print(sturctured_ouput['summary'])
print(sturctured_ouput['sentiment'])