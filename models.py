from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()

model = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7, max_tokens=1000)
#result=model.invoke("Hello, how are you?")
#print(result.content)

