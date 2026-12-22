from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model="gpt-5.4-mini")
result = llm.invoke(input="Hello, How are you?")

print(result)