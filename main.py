from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

TOKEN = "8318085474:AAGP7yS43M0vAe-3pQ-KQOdJbCJuNV_Mdxk"  # вставь сюда токен от BotFather

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "👋 Привет! Я — бот «Помощник студента».\n\n"
        "Я помогу тебе не забывать про пары, дедлайны и заметки.\n\n"
        "Используй команду /help, чтобы узнать, что я умею."
    )

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "📚 Команды:\n"
        "/schedule — показать расписание\n"
        "/notes — показать заметки\n"
        "/deadlines — показать дедлайны\n"
        "/help — помощь"
    )

@dp.message(Command("schedule"))
async def schedule(message: Message):
    await message.answer(
        "📅 Расписание на неделю:\n"
        "Пн — Математика\n"
        "Вт — Физика\n"
        "Ср — Программирование\n"
        "Чт — Английский\n"
        "Пт — Проектная работа"
    )

@dp.message(Command("notes"))
async def notes(message: Message):
    await message.answer(
        "📝 Твои заметки:\n"
        "- Повторить формулы по физике\n"
        "- Подготовить презентацию по истории\n"
        "- Сдать отчёт по лабораторной"
    )

@dp.message(Command("deadlines"))
async def deadlines(message: Message):
    await message.answer(
        "⏰ Ближайшие дедлайны:\n"
        "- Проект по информатике — до 20 октября\n"
        "- Эссе по английскому — до 23 октября\n"
        "- Контрольная по физике — 25 октября"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
