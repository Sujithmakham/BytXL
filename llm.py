from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-pro',temperature=0.5
)
res = llm.invoke('I want to develop a project using machine learning ')

print(res)