import streamlit as st
import utils

default_model = 'qwen2.5-coder:7b'
st.title(':llama: RUN AI OFFLINE MODELS')


if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role':'assistant', 
                    'content':'How Can I Help You'}]

for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

prompt = st.chat_input()
if prompt:
    st.session_state['messages'].append({
        'role':'user', 'content':prompt
    })
    st.chat_message('user').write(prompt)
    
    with st.spinner('Generating Answer ...'):
        response = utils.call_ollama_model(default_model, prompt)
    
    st.session_state['messages'].append({
        'role':'assistant', 'content':response
    })
    st.chat_message('assistant').write(response)