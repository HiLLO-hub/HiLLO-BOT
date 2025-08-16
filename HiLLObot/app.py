import streamlit as st
from chatbot import Hillobot

st.set_page_config(page_title="Hillobot", layout="centered")
st.title("🤖 Chat with Hillobot")

if "hillobot" not in st.session_state:
    st.session_state.hillobot = Hillobot()

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("You:", key="input")

if user_input:
    response = st.session_state.hillobot.get_response(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Hillobot", response))

for speaker, text in st.session_state.history:
    st.markdown(f"**{speaker}:** {text}")