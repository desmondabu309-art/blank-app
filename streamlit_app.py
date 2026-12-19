 import streamlit as st

st.set_page_config(page_title="AbuGPT", page_icon="🤖")
st.title("🤖 AbuGPT")
st.write("Welcome Abu! Ask me anything.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

prompt = st.chat_input("Ask AbuGPT...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    reply = f"You asked: '{prompt}'. \n\nI am AbuGPT, built by Abu in Ghana! I am still learning, but I can help you with ideas, homework, business, and coding. What else do you want to know?"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
