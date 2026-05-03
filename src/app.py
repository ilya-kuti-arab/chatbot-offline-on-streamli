from utils import call_ollama_model
import streamlit as st

st.title (":llama: RUN AI OFFLINE MODELS")

default_model = "qwen2.5-coder:7b"

if "messages" not in st.session_state:
    st.session_state["message"] = [{"role":"assistant", "content": "How Can I help you"}]

for msg in st.session_state ["message"]:
    st.chat_message (msg["role"]).write(msg["content"])

promt = st.chat_input()
if promt:
    st.session_state ["message"].append ({"role":"user", "content":promt})
    st.chat_message ("user").write(promt)
    with st.spinner ("Generate Anwer..."):
        response = call_ollama_model (default_model, promt)
    st.session_state ["message"].append({"role":"assistant", "content":response})

    st.chat_message ("assistant").write(response)