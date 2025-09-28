import requests
import streamlit as st

def get_openai_response(input_text):
    response  = requests.post("http://localhost:8000/essay/invoke", json={"role":"user", "content":input_text})
    
    return response.json()["message"]["content"]


def get_Ollama_response(input_text):
    response  = requests.post("http://localhost:8000/poem/invoke", json={"role":"user", "content":input_text})
    
    return response.json()["content"]


st.title("Langchain OpenAI Chat")
input_text = st.text_area("Enter your essay here...")
input_text1 = st.text_area("Enter your poem here...")


if input_text:
    st.write(get_openai_response(input_text))

if input_text1: 
    st.write(get_Ollama_response(input_text1))