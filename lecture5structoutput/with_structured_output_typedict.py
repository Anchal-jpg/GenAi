from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
#Schema
class Review(TypedDict):
  summary: str
  sentiment: str
structured_model=model.with_structured_output(Review)
result=structured_model.invoke("""I recently bought the Noise Air Buds 3 Pro, and honestly, I’m quite impressed.
The sound quality is crisp with deep bass, and the battery life easily lasts more than 5 hours on a single charge.
However, the touch controls sometimes lag, which is a bit frustrating.
The design feels premium and fits comfortably in the ear.
Overall, it’s a great value for money, especially under ₹2,000.""")
print(result)


