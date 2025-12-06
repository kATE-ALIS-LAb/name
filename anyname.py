import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = '7726879419:AAEqh1qCSWFMpiTEAMLl5qybndO-Xfw0f0k'

bot=Bot(token=BOT_TOKEN)
dp=Dispatcher()

dp.message(Command('Start'))
async def cmd_start(message: Types.Message):
    await message.answer('Приветики!')

async def main():
    await dp.start_polliting(bot)

if _name_ == '_main_':
    asyncio.run(main())