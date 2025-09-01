import streamlit as st
import os
import requests
import json
from dotenv import load_dotenv

# 🔑 Load API Key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
API_URL = "https://api.groq.com/openai/v1/chat/completions"

# 🎨 Streamlit page settings
st.set_page_config(page_title="📚 Study Buddy Pro", layout="wide")
st.title("📚 Study Buddy Pro Chatbot Assistant")

# 🌟 Initialize session state
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# 📝 Sidebar Options
st.sidebar.title("⚙️ Options")

# 🔘 Select Model dropdown
model_options = ["llama-3.1-8b-instant", "llama-2-7b-chat", "gpt-3.5-turbo"]
selected_model = st.sidebar.selectbox("Select Model", model_options)

# 🎚️ Model Settings
st.sidebar.subheader("Model Settings")
temperature = st.sidebar.slider("Temperature", 0.0, 1.5, 0.7, 0.1)  # <-- Parenthesis fixed
max_tokens = st.sidebar.slider("Max Tokens", 100, 2000, 500, 50)     # <-- Parenthesis fixed

# 💬 Chat UI
user_input = st.text_input("💬 Ask me anything about your studies:")

if user_input:
    # Add user message
    st.session_state["messages"].append({"role": "user", "content": user_input})

    try:
        # API call to Groq
        headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
        payload = {
            "model": selected_model,
            "messages": st.session_state["messages"],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code == 200:
            bot_reply = response.json()["choices"][0]["message"]["content"]
            # Long answer
        else:
            bot_reply = f"❌ Error {response.status_code}: {response.text}"

    except Exception as e:
        bot_reply = f"⚠️ Exception: {str(e)}"

    # Add bot reply
    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

# 🖥️ Display chat
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(f"👩 **You:** {msg['content']}")
    else:
        st.markdown(f"🤖 **Bot:** {msg['content']}")
