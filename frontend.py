# app.py

import streamlit as st
from backend import ask_gpt

st.set_page_config(page_title="Mini Chatbot", page_icon="🤖")

st.title("🤖 Mini-Chatbot avec GROQ")
st.write("Pose une question, et le modèle avec mémoire te répondra — en complimentant Hakim 😉")

# Session pour afficher l'historique côté Streamlit
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage de l'historique dans l'UI
for role, msg in st.session_state.messages:
    if role == "user":
        st.chat_message("user").markdown(msg)
    else:
        st.chat_message("assistant").markdown(msg)

# Zone d’entrée utilisateur
prompt = st.chat_input("Écris ta question...")

if prompt:
    # Afficher immédiatement la question
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append(("user", prompt))

    # Obtenir réponse du backend
    response = ask_gpt(prompt)

    # Afficher réponse
    st.chat_message("assistant").markdown(response)
    st.session_state.messages.append(("assistant", response))
