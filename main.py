import os
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)

async def boas_vindas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for pessoa in update.message.new_chat_members:
        if pessoa.is_bot:
            continue

        await update.message.reply_text(
            f"👋 Seja bem-vindo(a), {pessoa.first_name}!\n\n"
            "Você está na Central de Coletas 22! ❤️\n"
            "Ficamos felizes com sua chegada!"
        )

def main():
    app = Application.builder().token(
        os.environ["BOT_TOKEN"]
    ).build()

    app.add_handler(
        MessageHandler(
            filters.StatusUpdate.NEW_CHAT_MEMBERS,
            boas_vindas
        )
    )

    app.run_polling()

if __name__ == "__main__":
    main()
