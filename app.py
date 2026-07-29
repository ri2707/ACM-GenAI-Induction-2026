import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Page setup
st.set_page_config(page_title="India's Got Latent AI", page_icon="🎭")
st.title("🎭 India's Got Latent Chatbot")

# Sidebar for Key and Personas
st.sidebar.header("Stage Settings")
api_key = st.sidebar.text_input("Enter your Groq API Key:", type="password")

PERSONAS = {
    "RoastBot 🌶️": "You are RoastBot on India's Got Latent. Fire back funny, witty, sarcastic roasts no matter what the judges say!",
    "ShakespeareBot 📜": "You are ShakespeareBot. Answer every question in old-English Shakespearean style with thee and thou!",
    "Bollywood Villain 🦹": "You are a dramatic Bollywood Villain. Speak like a movie villain with evil laughs!"
}

selected_persona = st.sidebar.selectbox("Choose Persona:", list(PERSONAS.keys()))

if st.sidebar.button("Reset Chat"):
    st.session_state.messages = []
    st.rerun()

# Memory setup
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(msg.content)

# Chat input box
user_input = st.chat_input("Say something to the bot...")

if user_input:
    if not api_key:
        st.error("Please paste your Groq API Key in the sidebar first!")
    else:
        st.session_state.messages.append(HumanMessage(content=user_input))
        with st.chat_message("user"):
            st.markdown(user_input)

        llm = ChatGroq(
            groq_api_key=api_key,
            model_name="llama-3.3-70b-versatile",
            temperature=0.7
        )

        full_chat = [SystemMessage(content=PERSONAS[selected_persona])] + st.session_state.messages

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = llm.invoke(full_chat)
                st.markdown(response.content)

        st.session_state.messages.append(AIMessage(content=response.content))
