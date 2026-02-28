from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

print("Loaded Google API Key:", os.getenv("GOOGLE_API_KEY")[:10], "...")

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    tempreture=0,
    max_retries=2,
)
result = model.invoke("write 5 lines poem on global engnineering coolege jabalpur ")
print("\n\n\n\n\n\n\n\n")
print(result.content)
print("\n\n\n\n\n\n\n\n")
