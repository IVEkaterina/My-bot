from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.filters import Command

from data import keys_doing, build_doing, build_items, get_idea

import asyncio

TOKEN = "7425603617:AAHnQwslmSCqCEtcv5oC1YmZgAzNfpqHvd4"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command(commands="start"))
async def start_handler(message: Message):
    await message.answer(text="Выберите категорию:",
                         reply_markup=await build_doing())


@dp.callback_query(F.data)
async def click(call: CallbackQuery):
    if call.data in keys_doing():
        await call.message.edit_reply_markup(reply_markup=await build_items(call.data))
        return

    key, var = call.data.split("*")

    await call.message.delete()

    await call.message.answer(text=await get_idea(key, var),
                              reply_markup=ReplyKeyboardRemove())

    await call.message.answer(text='Нажмите /start, чтобы выбрать новую категорию')


async def main():
    await dp.start_polling(bot, close_bot_session=True)


if __name__ == "__main__":
    asyncio.run(main())