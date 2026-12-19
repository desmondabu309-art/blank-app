 import streamlit as st
st.set_page_config(page_title="AbuGPT")
st.title("AbuGPT")
st.write("Ask me anything!")
q = st.text_input("Your question:")
if st.button("Ask"):
    st.write("You asked: " + q)
    st.write("AbuGPT says: Great question! I am still learning.")
