import os
from dotenv import load_dotenv
from telebot import TeleBot
from telebot.types import  Message

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')

bot = TeleBot(token=BOT_TOKEN)

@bot.message_handler(commands=['start','help','info'])
def handle_command_start(message:Message):
    chat_id = message.chat.id


    if message.text =='/start':
        bot.send_message(chat_id,f'Привет, это первый бот')
    elif message.text =='/help':
        bot.send_message(chat_id,'Этот бот,нужен для урока')
    elif message.text =='/info':
        bot.send_message(chat_id,'Это бот')

@bot.message_handler(content_types=['text','photo','video'])
def react_to_message(message: Message):
    chat_id = message.chat.id
    if message.text:
        bot.send_message(chat_id,f'Your text: {message.text}')
        print(message.text)
    elif message.photo:
        photo = message.photo[-1].file_id
        bot.send_photo(chat_id, photo, caption='ваша фотка')
    elif message.video:
        video = message.video.file_id
        bot.send_video(chat_id, video, caption='вашe видео')


bot.polling(none_stop=True)