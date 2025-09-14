import requests
import telebot
import json

with open('config.json', 'r') as file: #with ensures the file closes after reading, mode for reading is 'r'
    data = json.load(file)
token = data["token"]

bot = telebot.TeleBot(token, parse_mode=None) # You can set parse_mode by default. HTML or MARKDOWN

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message,"OPUL OVUNQUE!!! 😱")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
	bot.reply_to(message, message.text)

bot.infinity_polling()