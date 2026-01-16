import os
import telebot

# Токен берётся из переменных окружения
TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! 👋\n"
        "Я чат-бот для подготовки к ОГЭ по информатике.\n\n"
        "Доступные команды:\n"
        "/theory — теория\n"
        "/test — тест"
    )

@bot.message_handler(commands=['theory'])
def theory(message):
    bot.send_message(
        message.chat.id,
        "📘 ТЕОРИЯ\n\n"
        "Информация — это сведения об окружающем мире.\n"
        "Алгоритм — это последовательность действий.\n"
        "1 байт = 8 бит."
    )

@bot.message_handler(commands=['test'])
def test(message):
    bot.send_message(
        message.chat.id,
        "❓ Вопрос ОГЭ:\n"
        "Сколько бит в одном байте?"
    )

@bot.message_handler(func=lambda message: message.text.isdigit())
def check_answer(message):
    if message.text == "8":
        bot.send_message(message.chat.id, "✅ Верно! Молодец.")
    else:
        bot.send_message(message.chat.id, "❌ Неверно. Правильный ответ: 8.")

bot.polling()
