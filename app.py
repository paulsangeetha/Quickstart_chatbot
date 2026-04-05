import streamlit as st
import requests

# ----------------------------
# Page config
# ----------------------------
st.set_page_config(page_title="Sarvam Chatbot", page_icon="🤖")

st.title("🤖 Sarvam AI Chatbot")
st.write("Simple chatbot using Sarvam Chat Completions API")

# ----------------------------
# API Key Input
# ----------------------------
api_key = st.text_input("Enter your Sarvam API Key", type="password")

# ----------------------------
# User Input
# ----------------------------
user_input = st.text_area("Enter your question:")

# ----------------------------
# Function to call API
# ----------------------------
def get_chat_response(api_key, user_input):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "sarvam-m",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input},
        ],
        "temperature": 0.7,
    }

    response = requests.post(
        "https://api.sarvam.ai/v1/chat/completions",
        headers=headers,
        json=data,
        timeout=30
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

# ----------------------------
# Button Action
# ----------------------------
if st.button("Ask"):
    if not api_key:
        st.warning("⚠️ Please enter your API key")
    elif not user_input.strip():
        st.warning("⚠️ Please enter a question")
    else:
        with st.spinner("Thinking..."):
            try:
                response = get_chat_response(api_key, user_input)
                st.success("Response:")
                st.write(response)

            except requests.exceptions.RequestException as e:
                st.error(f"❌ API Error: {e}")