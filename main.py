from math import trunc
from operator import truediv
from urllib.parse import urljoin

from telebot import types
import telebot
import sqlite3
from telebot.types import WebAppInfo

from telebot.types import WebAppInfo

bot = telebot.TeleBot('8395505220:AAEHWJRLmsf-ZI1suZ2ieQLpVa7H6_kEMc4')
num = ''


@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect('magazin.sql')
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, tel int(50), adress varchar(50))')
    conn.commit()
    cur.close()
    conn.close()
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('Katalog')
    btn4 = types.KeyboardButton("Ro'yhatdan o'tish")
    markup.row(btn1, btn4)
    btn2 = types.KeyboardButton('Info')
    btn3 = types.KeyboardButton('Help')
    markup.row(btn2, btn3)
    btn5 = types.KeyboardButton('Web sahifani ochish', web_app=WebAppInfo('https://www.youtube.com/'))
    markup.row(btn5)
    bot.send_message(message.chat.id, f"Assalomu alaykum, <em>{message.from_user.first_name}</em>!.", reply_markup=markup, parse_mode='html')
    bot.register_next_step_handler(message, on_click)
    # bot.register_next_step_handler(message, phone_number)

def phone_number(message):
    global num
    num = message.text.strip()
    bot.send_message(message.chat.id, f"adresingizni kiriting📍")
    bot.register_next_step_handler(message, adress)

def adress(message):
    addr = message.text
    conn = sqlite3.connect('magazin.sql')
    cur = conn.cursor()
    cur.execute(f"INSERT INTO users (tel, adress) VALUES ('%s', '%s')" % (num, addr))
    conn.commit()
    cur.close()
    conn.close()
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Mening ma'lumotlarim", callback_data='user_info'))
    bot.send_message(message.chat.id, "ma'lumotlar yuborildi!", reply_markup=markup)
    bot.register_next_step_handler(message, on_click)






@bot.message_handler(commands=['katalog'])
def main(message):
    pepsi = open('./pepsi-052.jpg', 'rb')
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('website', url='https://www.youtube.com/')
    btn2 = types.InlineKeyboardButton('ortga', callback_data='delete')
    markup.row(btn1, btn2)
    bot.send_photo(message.chat.id, pepsi, reply_markup=markup)
    bot.send_message(message.chat.id, f"Katalog... ", reply_markup=markup)

@bot.message_handler(commands=['start', 'main', 'hello'])
def main(message):
    bot.send_message(message.chat.id, f"Assalomu alaykum, <em>{message.from_user.first_name}</em>! mahsulotlarni ko'rish uchun /katalog deb yozing. batafsil ma'lumot uchun /help ni bosing", parse_mode='html')

@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id, f"<b>Bot haqida batafsil</b>: /info.  aloqa uchun: <u>+998 88-888-88-88</u>", parse_mode='html' )

@bot.message_handler(commands=['ortga'])
def main(message):
    bot.send_message(message.chat.id, f"Batafsil ma'lumot uchun /help bosing")

@bot.message_handler(commands=['info'])
def main(message):
    bot.send_message(message.chat.id, f"Bu bot nimalar qila oladi:", parse_mode='html')

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    if callback.data == 'delete':
        bot.delete_message(callback.message.chat.id, callback.message.message_id)


@bot.message_handler()
def on_click(message):
    if message.text == 'Katalog':
        bot.send_message(message.chat.id, "tovarlar...")
    if message.text == 'Info':
        bot.send_message(message.chat.id, f"Bu bot nimalar qila oladi:", parse_mode='html')
    if message.text == 'Help':
        bot.send_message(message.chat.id, f"<b>Bot haqida batafsil</b>: /info.  aloqa uchun: <u>+998 88-888-88-88</u>", parse_mode='html')
    if message.text == "Ro'yhatdan o'tish":
        bot.send_message(message.chat.id,f"Ushbu botdan foydalanish uchun telefon raqamingizni kiriting📞", parse_mode='html')
        bot.register_next_step_handler(message, phone_number)


# @bot.message_handler()
# def info(message):
#     if message.text.lower() == 'katalog':
#         bot.send_message(message.chat.id, 'katalog...')
#     elif message.text.lower() == 'ortga':
#         bot.reply_to(message, f'bla bla bla')


bot.polling(non_stop=True)