import telebot
import config
import AI
import reve

API_TOKEN = config.token

bot = telebot.TeleBot(API_TOKEN)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Привет, я бот-рифмоплёт, могу создать стишок и картинку к нему. Напиши на какую тему ты бы хотел чтобы я сочинил стишок")

@bot.message_handler(commands=['image'])
def send_image(message):
    bot.reply_to(message, "С помощью этой команды я могу создать картинку. На какую тему ты бы хотел чтобы я создал картинку?")

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    text = AI.gpt(message.text)
    reve.generate_reve_image(text)
    bot.reply_to(message, text)
    bot.send_photo(message.chat.id, open("reve_image.png", "rb"))


bot.infinity_polling()