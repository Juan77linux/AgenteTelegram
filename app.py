
# ==========================================
# INTERFAZ WEB DEL AGENTE INTELIGENTE
# ==========================================

import streamlit as st
from agente import responder

# 1. Configuración de la página
st.set_page_config(
    page_title="Agente Inteligente",
    page_icon="🤖",
    layout="centered"
)

# 2. Encabezado de la interfaz
st.title("🤖 Agente Inteligente")
st.subheader("Asistente virtual de atención al cliente")
st.write("Escribe tu pregunta y nuestro agente te ayudará.")

# 3. Inicializar el historial de mensajes
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# 4. Mostrar el historial de conversación
for mensaje in st.session_state.mensajes:
    with st.chat_message(mensaje["rol"]):
        st.markdown(mensaje["contenido"])

# 5. Recibir la pregunta del usuario
pregunta = st.chat_input("Escribe tu pregunta aquí...")

if pregunta:

    # Mostrar y guardar la pregunta
    st.session_state.mensajes.append({
        "rol": "user",
        "contenido": pregunta
    })

    with st.chat_message("user"):
        st.markdown(pregunta)

    # 6. Consultar al agente inteligente
    with st.chat_message("assistant"):
        with st.spinner("Generando respuesta..."):
            try:
                respuesta = responder(pregunta)

            except Exception as error:

                # Registrar el error en Render
                print(
                    f"Error de Gemini: {type(error).__name__}, "
                    f"Codigo: {getattr(error, 'code', 'desconocido')}, "
                    f"Estado: {getattr(error, 'status', 'desconocido')}",
                    flush=True
                )

                respuesta = (
                    "No fue posible generar una respuesta. "
                    "Intenta nuevamente."
                )

        st.markdown(respuesta)

    # 7. Guardar la respuesta
    st.session_state.mensajes.append({
        "rol": "assistant",
        "contenido": respuesta
    })

# 8. Botón para limpiar la conversación
if st.sidebar.button("Nueva conversación"):
    st.session_state.mensajes = []
    st.rerun()

# 9. Información del sistema
st.sidebar.title("Información del agente")
st.sidebar.write("Modelo: Gemini 3.5 Flash Lite")
st.sidebar.write("Interfaz: Streamlit")
st.sidebar.write("Lenguaje: Python")
