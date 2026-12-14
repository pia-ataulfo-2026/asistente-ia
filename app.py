"""Interfaz del asistente. Arrancar con:  streamlit run app.py"""
import streamlit as st

from llm import MODO_PRUEBA, MODELO, responder

st.set_page_config(page_title="Asistente IA", page_icon="🤖")
st.title("Byte · asistente del curso")
if MODO_PRUEBA:
    st.caption("Modo prueba: no hay clave en .env")
else:
    st.caption(f"Conectado a {MODELO}")

if "historial" not in st.session_state:        # session_state guarda datos entre recargas de la página
    st.session_state.historial = []

for mensaje in st.session_state.historial:     # pintar la conversación hasta ahora
    with st.chat_message(mensaje["role"]):
        st.write(mensaje["content"])

pregunta = st.chat_input("Escribe tu pregunta")
if pregunta:
    st.session_state.historial.append({"role": "user", "content": pregunta})
    with st.chat_message("user"):
        st.write(pregunta)
    texto = responder(st.session_state.historial)
    st.session_state.historial.append({"role": "assistant", "content": texto})
    with st.chat_message("assistant"):
        st.write(texto)
