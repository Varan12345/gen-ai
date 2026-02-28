
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
assert token, "Set HUGGINGFACEHUB_API_TOKEN in .env"
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation",
    huggingfacehub_api_token=token,
    # Generation controls (safe, sensible defaults)
    max_new_tokens=128,
    temperature=0.3,
    top_p=0.9,
    repetition_penalty=1.1,
)
model = ChatHuggingFace(llm=llm)
# Simple single-turn call
response = model.invoke("What is the capital of India?")
print(response.content)
