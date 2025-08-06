from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
vector = embeddings.embed_query("Capital of Andhra Pradesh")

print(vector)
document=[
' My name is Mujith',"I am from Guntur", "I am a technical trainer and a full-time employee at ByteXL",'Thank You']
vector=embeddings.embed_documents(document)
print(vector)
