from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
chat_history=[]
while True:
  user_input=input('You: ')
  chat_history.append(user_input)
  if user_input=='exit':
    break
  result=model.invoke(chat_history)
  chat_history.append(result.content)
  print('AI: ',result.content)
print(chat_history)

# import google.generativeai as genai
# import os

# # put your API key here temporarily (don’t share it publicly again)
# os.environ["GOOGLE_API_KEY"] = "AIzaSyB_M57Gj-hwmLzs5QcQfTJUB9CEQqo_KIA"

# try:
#     genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
#     models = list(genai.list_models())
#     print("✅ API key is valid!")
#     print("Available models:")
#     for m in models:
#         print("-", m.name)
# except Exception as e:
#     print("❌ API key might be invalid or expired.")
#     print("Error:", e)
