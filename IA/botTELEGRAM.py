from telegram.ext import Application, MessageHandler, filters
import ollama


TELEGRAM_TOKEN = "8380066373:AAHXmKz9Kei7hOUL40bNdAyr4sivL6zKkeA"


async def responder(update, context):
    user_message = update.message.text

    
    response = ollama.chat(
        model="gemma3",
        messages=[{"role": "user", "content": user_message}]
    )

    resposta_ollama = response["message"]["content"]

    
    await update.message.reply_text(resposta_ollama)


app = Application.builder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

print("Bot rodando manda mensagem no Telegram!")
app.run_polling()