import streamlit as st
import time as te

# Initialize session state if not already set
if 'counter' not in st.session_state:
    st.session_state.counter = 0

st.title("Chatbot Example")

prompt = st.chat_input("Enter your Question")
if prompt:
    st.write(prompt)

message = st.chat_message("assistant")
with message.container():
    message.write("How can I help you?")

# # Simulate processing time
# with st.spinner("wait for your question"):
#     te.sleep(3)

st.write("Done...")

st.write(f"session_state: {st.session_state}")
st.write(f"Counter: {st.session_state.counter}")

if st.button("add counter"):
    st.session_state.counter += 1
    st.rerun()  # To update the display after button click

if st.button ("Sub counter"):
    st.session_state.counter -= 1
    st.write (st.session_state)


a = 2

if 'a' == 2:
    print ("True")