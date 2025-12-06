import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "8011605525:AAFDo3H4Lr--jvSCCKx7LiDGaTnI3e6sJUI"

bot=Bot(token=BOT_TOKEN)
dp=Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Приветики!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())