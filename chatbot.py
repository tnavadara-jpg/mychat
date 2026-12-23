import streamlit as st
from openai import OpenAI

st.title("💬 AI Chatbot")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Ask me anything")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=st.session_state.messages
        )

        reply = response.output_text

        with st.chat_message("assistant"):
            st.write(reply)

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

    except Exception:
        st.error("Could not get an AI response. Check your API setup.")
