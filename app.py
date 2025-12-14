import streamlit as st
import openai

# Add your OpenAI API key here
openai.api_key = "YOUR_OPENAI_API_KEY"

st.title("AI Customer Support Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

def generate_response(user_input):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful customer support assistant."},
                {"role": "user", "content": user_input}
            ],
            temperature=0.7,
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

def send_message():
    user_input = st.session_state.user_input
    if user_input:
        st.session_state.messages.append({"user": user_input})
        bot_response = generate_response(user_input)
        st.session_state.messages.append({"bot": bot_response})
        st.session_state.user_input = ""

st.text_input("Type your message:", key="user_input", on_change=send_message)

for chat in st.session_state.messages:
    if "user" in chat:
        st.markdown(f"**You:** {chat['user']}")
    if "bot" in chat:
        st.markdown(f"**Bot:** {chat['bot']}")
