import streamlit as st

st.title("🤖 Meenakshi's AI Chatbot")

# chatbot responses
responses = {
    "hello": "Hi there! 👋",
    "hi": "Hello! 👋",
    "how are you": "I'm doing great! How about you?",
    "what is your name": "I am Meenakshi's chatbot 🤖",
    "bye": "Goodbye! Have a nice day!"
}

# chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# user input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    reply = responses.get(user_input.lower(), "Sorry, I don't understand that yet.")

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)