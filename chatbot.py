import streamlit as st

st.title("💬 My Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Type your message here")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    text = prompt.lower().strip()

    if text in ["hi", "hello", "hey"]:
        reply = "Hello! How are you?"
    elif "your name" in text:
        reply = "My name is ChatBot!"
    elif "how are you" in text:
        reply = "I'm doing well!"
    elif text == "bye":
        reply = "Goodbye!"
    else:
        reply = "Sorry, I don't understand yet."

    with st.chat_message("assistant"):
        st.write(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
