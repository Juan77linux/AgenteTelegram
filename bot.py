
# ==========================================
# INTEGRACIÓN DEL AGENTE CON TELEGRAM
# ==========================================

import os
import asyncio
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from agente import responder

# 1. Cargar el token de Telegram
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# 2. Comando de bienvenida
async def iniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! 🤖\n"
        "Soy tu asistente inteligente de atención al cliente.\n\n"
        "Escribe tu pregunta y con gusto te ayudaré."
    )

# 3. Procesar los mensajes del usuario
async def recibir_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):

    mensaje = update.message.text

    try:
        # Mostrar que el bot está escribiendo
        await update.message.chat.send_action("typing")

        # Consultar al agente inteligente
        respuesta = await asyncio.to_thread(responder, mensaje)

        # Enviar la respuesta a Telegram
        for i in range(0, len(respuesta), 4000):
            await update.message.reply_text(respuesta[i:i+4000])

    except Exception:
        await update.message.reply_text(
            "Ocurrió un error. Intenta nuevamente."
        )

# 4. Configurar y ejecutar el bot
def main():

    if not TOKEN:
        raise ValueError("No se encontró el token de Telegram")

    app = Application.builder().token(TOKEN).build()

    # Registrar el comando /start
    app.add_handler(CommandHandler("start", iniciar))

    # Registrar los mensajes de texto
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            recibir_mensaje
        )
    )

    print("Bot de Telegram iniciado correctamente...")

    # Mantener el bot escuchando mensajes
    app.run_polling()

# 5. Iniciar el programa
if __name__ == "__main__":
    main()
