from aiogram import Router,F
from aiogram.types import InlineQuery, InlineQueryResultCachedPhoto, InlineQueryResultPhoto

router = Router()

@router.inline_query()
async def show_photo(query: InlineQuery):
    result = InlineQueryResultCachedPhoto(
        id="10000",
        photo_file_id="AgACAgIAAxkBAAOzaZRrqhHIn5wpQ6NAuKWWJc2eKn4AAnURaxv2nKhIjoTf42CelzcBAAMCAANtAAM6BA",
        title="img",
        caption="Zo`r",
    )
    await query.answer(results=[result], cache_time=1)
