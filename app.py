from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPEN_API_KEY"] = os.getenv("OPEN_API_KEY") or "YOUR_OPENAI_API_KEY_HERE"
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv('LANGCHAIN_API_KEY')


##prompt

prompt = ChatPromptTemplate.from_messages(
    [
        ("Sytem","Your are a helpful AI assistant that can answer questions about programming and software development."),
        ("User" , "Question:{question}")
    ]
)

#streamlit framework

st.title("Langchain OpenAI Chat")
input_text = st.text_area("Enter your question here...")


#openAi llm
llm = ChatOpenAI(model="gpt-3.5-turbo", prompt=prompt, output_parser=StrOutputParser())
chain = prompt|llm|output_parser


if input_text:
    st.write(chain.invoke({'question':input_text})) 