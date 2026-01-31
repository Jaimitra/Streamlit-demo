from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.globals import set_debug

set_debug(True)

llm = ChatOllama(model="mistral")
st.title("Ask Anything")
question = st.text_input("Enter the query: ")
if question:
    response=llm.invoke(question)
    st.write(response.content)