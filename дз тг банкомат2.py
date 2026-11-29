import telebot
from telebot import types
import requests

TOKEN ='YOUR_BOT_TOKEN'
API_KEY = 'YOUR_API_KEY'
bot = telebot.TeleBot(TOKEN)

 #СПИСОК ВОЛЮТ

currencies = ['USD','JPY','KZT','RUB','EUR']

 #фукция клавиятуры с кнопками

def create_currency_button():
     markup = typse.ReplyKeyboardMarkup(resize_keyboard=True)
     for currency in currencies:
         markup.add(typse.KeyboardButton(currency))
     return markup

 #функция для получени курс волют по апи

def get_exchange_rate(base_currency,target_currency):
     url = 'https://v6.exchangerate-api.com/v6/68ede66a647ab92a48dca8d5/latest/USD'
     response = requests.get(url)
     data = response.json()
     if response.status_code == 200:
         return data['conversion_rates'].get(target_currency, None)
     else:
         return None

#старт

@bot.message_handler(commands=['start'])

def send_welcome(message):
    bot.send_message(
        message.chat.id,
        'Hello, Im Verity, your personal helper friend. Ask me anything. I know'
        ' everything!',
    )
@bot.message_handler(content_types=['text'])
def handle_currency_choice(message):
    base_currency = message.text
    bot.send_message(message.chat.id, 'Выберите валюту пжжж для конвертаций')
    bot.register_next_step_handler(
        message, get_target_currency, base_currency
    )

def get_target_currency(message, base_currency):
    target_currency = messege.text
    bot.send_message(
        message.chat.id,
        f'Ввидите сумму для конвертации из {base_currency} в'
        f'{target_currency}:',
    )
    bot.register_next_step_handler(
        message, get_target_currency, base_currency, target_currency
    )

    def convert_currency(message, base_currency, target_currency):
        try:
            amount = float(message.text)
            rate = get_exchange_rate(base_currency, target_currency)
            if rate:
                converted_amount = amount * rate
                bot.send_message(
                    message.chat.id,
                    f'{amount} {base_currency} = {round(converted_amount, 2)}'
                    f' {target_currency}',
                )
            else:
                bot.send_message(message.chat.id, 'Не удалось получить курс валют')
        except ValueError:
            bot.send_message(message.chat.id, 'Ошибка: Введите корректную сумму.')

    # Команда /help

    @bot.message_handler(commands=['help'])

    def help_command(message):
        bot.send_message(
            message.chat.id,
            'Введите сумму и выберите валюты для конвертации.',
        )

    # Запуск бота
    bot.polling()
