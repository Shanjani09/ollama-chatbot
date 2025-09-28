from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os
# Create the prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("user", "Question: {question}")
])

st.title("Using Ollama")
user_input = st.text_input("Enter the text...")

# Initialize Ollama model
llm = Ollama(model="llama2")
output_parser = StrOutputParser()

# Create chain
chain = prompt | llm | output_parser

if user_input:
    response = chain.invoke({"question": user_input})
    st.write(response)
