from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint 
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("HUGGINGFACEHUB_API_KEY")

llm = HuggingFaceEndpoint(repo_id="zai-org/GLM-5.4", task="text-generation", huggingfacehub_api_token=token)

model = ChatHuggingFace(llm=llm)

model.invoke("How are you?")