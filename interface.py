import streamlit as st
import requests

st.set_page_config(page_title="Aura AI Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 Aura AI Chatbot")
st.write("Chat with your AI assistant!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("assistant").markdown(message["content"])

# Input box for user
if prompt := st.chat_input("Type your message..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Send to backend
    try:
        response = requests.post(
            "http://127.0.0.1:5000/chat",
            json={"message": prompt}
        )
        if response.status_code == 200:
            bot_reply = response.json().get("reply", "⚠️ No response")
        else:
            bot_reply = "⚠️ Error: Backend not responding"
    except Exception as e:
        bot_reply = f"⚠️ Failed to connect: {e}"

    # Add bot message to history
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    st.chat_message("assistant").markdown(bot_reply)

    # Rerun the app to refresh messages
    st.rerun()
