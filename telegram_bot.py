from telegram import Bot

TOKEN = "8261382346:AAF2L4hNy537tEya_ww0i_uEXiYguUk0HPM"
CHAT_ID = "520230464"

bot = Bot(token=TOKEN)

def send(msg):
    bot.send_message(CHAT_ID, msg)