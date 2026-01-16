import telebot
from telebot import types

TOKEN = "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН"
bot = telebot.TeleBot(TOKEN)

AUTHOR = "Самойленко Никита"
CLASS = "9А"
SCHOOL = "Муниципальное бюджетное общеобразовательное учреждение средняя общеобразовательная школа №52"

# ====== ВОПРОСЫ ======
questions = [
    ("Сколько бит в 1 байте?", "8"),
    ("Как называется пошаговая инструкция для решения задачи?", "алгоритм"),
    ("Минимальная единица информации?", "бит"),
    ("Устройство для ввода информации?", "клавиатура"),
    ("Какой язык программирования изучают в школе?", "python"),
    ("Что делает оператор if?", "ветвление"),
    ("Как называется повторяющаяся часть программы?", "цикл"),
    ("Как называется логическое значение истина/ложь?", "булево"),
    ("Сколько килобайт в 1 мегабайте?", "1024"),
    ("Как называется ошибка в программе?", "ошибка")
]

user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📘 Теория", "📝 Тест")
    markup.add("🎓 Режим экзамена", "ℹ О проекте")
    bot.send_message(
        message.chat.id,
        "Привет! 👋\n"
        "Я чат-бот для подготовки к ОГЭ по информатике.\n"
        "Выбери режим работы:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "📘 Теория")
def theory(message):
    bot.send_message(
        message.chat.id,
        "📘 ОСНОВНЫЕ ТЕМЫ ОГЭ:\n\n"
        "• Информация и кодирование\n"
        "• Алгоритмы\n"
        "• Логика\n"
        "• Основы программирования\n"
        "• Анализ данных"
    )

@bot.message_handler(func=lambda m: m.text == "📝 Тест")
def test_start(message):
    user_data[message.chat.id] = {"q": 0, "score": 0}
    ask_question(message.chat.id)

def ask_question(chat_id):
    q = user_data[chat_id]["q"]
    if q < len(questions):
        bot.send_message(chat_id, f"Вопрос {q+1}:\n{questions[q][0]}")
        bot.register_next_step_handler_by_chat_id(chat_id, check_answer)
    else:
        score = user_data[chat_id]["score"]
        bot.send_message(
            chat_id,
            f"🧾 Тест завершён!\n\n"
            f"Правильных ответов: {score} из {len(questions)}"
        )

def check_answer(message):
    q = user_data[message.chat.id]["q"]
    correct = questions[q][1].lower()
    if correct in message.text.lower():
        user_data[message.chat.id]["score"] += 1
    user_data[message.chat.id]["q"] += 1
    ask_question(message.chat.id)

@bot.message_handler(func=lambda m: m.text == "🎓 Режим экзамена")
def exam_start(message):
    user_data[message.chat.id] = {"q": 0, "score": 0}
    bot.send_message(
        message.chat.id,
        "🎓 РЕЖИМ ЭКЗАМЕНА\n\n"
        "10 вопросов, без подсказок. Начинаем."
    )
    ask_question(message.chat.id)

@bot.message_handler(func=lambda m: m.text == "ℹ О проекте")
def about(message):
    bot.send_message(
        message.chat.id,
        f"ℹ О ПРОЕКТЕ\n\n"
        "Telegram-бот для подготовки к ОГЭ по информатике\n\n"
        f"Создатель: {AUTHOR}\n"
        f"Класс: {CLASS}\n"
        f"Школа: {SCHOOL}"
    )

bot.polling(none_stop=True)
