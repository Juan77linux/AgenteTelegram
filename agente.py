
# ==========================================
# AGENTE INTELIGENTE CON GEMINI
# ==========================================

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Cargar las variables de entorno
load_dotenv()

# 2. Configurar la conexión con Gemini
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# 3. Definir las instrucciones del agente
INSTRUCCIONES = """
Eres un asistente inteligente de atención al cliente.
Responde siempre en español, de manera clara,
amable y concisa.

Puedes orientar a los clientes sobre productos,
pedidos, envíos y preguntas frecuentes.

No inventes precios ni información de pedidos.
Si no conoces una respuesta, indícalo.
"""

# 4. Función para generar respuestas
def responder(mensaje):
    respuesta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=mensaje,
        config=types.GenerateContentConfig(
            system_instruction=INSTRUCCIONES
        )
    )

    return respuesta.text

# 5. Prueba del agente desde la terminal
if __name__ == "__main__":
    print("Agente inteligente iniciado")
    print("Escribe 'salir' para finalizar.\n")

    while True:
        mensaje = input("Usuario: ")

        if mensaje.lower() == "salir":
            break

        try:
            print("Agente:", responder(mensaje))
        except Exception as error:
            print("Error:", error)
