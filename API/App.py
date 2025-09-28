from fastapi import FastAPI
from langchain.prompts import ChatPromptTemplate
from langchain.chat_models import ChatOpenAI
from langserve import add_routes
import uvicorn 
import os 
from langchain_community.llms import Ollama
from dotenv import load_dotenv

load_dotenv()

os.environ['OPENAI_API_KEY'] = "sk-1234567890"

app = FastAPI(
    title="Key Moment Extractor API",
    version="0.1",
    description="An API to extract key moments from videos using Gemma 3B.",
)



add_routes(
    app,
    ChatOpenAI(),
    path = "/chat",
)
model = ChatOpenAI()
llm = Ollama(model = "gemma3:1b")
prompt = ChatPromptTemplate.from_template(
    "Write me an essay about {topic} with in 100 words"
)
prompt = ChatPromptTemplate.from_template(
    "Write me an poem about {topic} with in 100 words"
)

add_routes(
    app,
    prompt|model,
    path="/essay",
)
add_routes(
    app,
    prompt|llm,
    path="/poem",
)

if(__name__ == "__main__"):
    uvicorn.run(app, host="localhost", port=8000)