import streamlit as st
import requests
from dotenv import load_dotenv
import os
import json
from datetime import datetime

# Load API key
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

# Streamlit UI
st.set_page_config(page_title="Aura AI Chatbot", page_icon="🤖")
st.title("🤖 Aura AI Chatbot")
st.write("Your friendly AI listener! Type a message below and chat freely.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Function to get AI response
def get_ai_response(user_input):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    payload = {
        "prompt": {"text": user_input},
        "temperature": 0.7,
        "candidate_count": 1
    }
    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["text"]
    except Exception as e:
        return f"⚠️ AI failed: {e}"

# User input
user_input = st.text_input("You:", key="input_box")

if user_input:
    # Avoid duplicate consecutive messages
    if not st.session_state.messages or st.session_state.messages[-1]["content"] != user_input:
        st.session_state.messages.append({"role": "user", "content": user_input, "time": datetime.now().strftime("%H:%M")})
        ai_reply = get_ai_response(user_input)
        st.session_state.messages.append({"role": "assistant", "content": ai_reply, "time": datetime.now().strftime("%H:%M")})

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"<div style='text-align: right; background-color:#DCF8C6; padding:5px; border-radius:10px; margin:5px 0;'>{message['content']} <br><sub>{message['time']}</sub></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='text-align: left; background-color:#F1F0F0; padding:5px; border-radius:10px; margin:5px 0;'>{message['content']} <br><sub>{message['time']}</sub></div>", unsafe_allow_html=True)

# Scroll to bottom automatically
st.markdown("<div style='height:50px'></div>", unsafe_allow_html=True)

