from telegram.ext import Application, CommandHandler
import asyncio, random

# Waifu list (abhi chhoti rakhi hai, baad me badha sakte ho)
waifus = [
    {"name": "Hinata", "img": "https://i.imgur.com/xxxxx.jpg"},
    {"name": "Asuna", "img": "https://i.imgur.com/yyyyy.jpg"},
    {"name": "Zero Two", "img": "https://i.imgur.com/zzzzz.jpg"}
]

current_waifu = None
group_id = "@Slave_your_waifu_bot"   # <- yaha apne Telegram group ka ID daalna hai

# /start command
async def start(update, context):
    await update.message.reply_text("Hello! Main tumhara Waifu Bot hoon 💕")

# /grab command
async def grab(update, context):
    global current_waifu
    if current_waifu:
        await update.message.reply_text(f"You grabbed {current_waifu['name']} 💖")
        current_waifu = None
    else:
        await update.message.reply_text("Abhi koi waifu available nahi hai 😢")

# Waifu auto send
async def send_waifu(app):
    global current_waifu
    while True:
        current_waifu = random.choice(waifus)
        await app.bot.send_photo(
            chat_id=group_id,
            photo=current_waifu["img"],
            caption=f"A new waifu appeared: {current_waifu['name']} 🌸\nType /grab to claim!"
        )
        await asyncio.sleep(600)  # 600 sec = 10 min

# Main function
def main():
    app = Application.builder().token(8408998512:AAGcbJjy_S_lmkXNDClnt6fAmPv2yiXaGI8).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("grab", grab))

    # background task
    app.create_task(send_waifu(app))

    app.run_polling()

if __name__ == "__main__":
    main()
