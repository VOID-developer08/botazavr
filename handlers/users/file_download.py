from aiogram import Router, F, Bot
from aiogram.types import Message

router = Router()


@router.message(F.document)
async def file_download(message: Message, bot: Bot):
    file_name = message.document.file_name

    await bot.download(
        file=message.document.file_id,
        destination=f"dododo/{file_name}",
    )

    await message.reply(f"{file_name} Fayling o'tdi kep at🗃️📂")

@router.message(F.photo)
async def photo_handler(message: Message, bot: Bot):
    rasm = message.photo[-1]
    file_name = rasm.file_unique_id

    await bot.download(
        file=rasm,
        destination=f"dododo/phototo/{file_name}.png"
    )

    await message.reply(f"{file_name} Rasm o'tdi thanks")


@router.message(F.audio)
async def audio_handler(message: Message, bot: Bot):
    file_name = message.audio.file_name

    await bot.download(
        file=message.audio,
        destination=f"dododo/adudu/{file_name}"
    )

    await message.reply("Ramatillo audio getti")

@router.message(F.video)
async def video_handler(message: Message, bot: Bot):
    file_name = message.video.file_name

    await bot.download(
        file=message.video,
        destination=f"dododo/vidudu/{file_name}"
    )

    await message.reply("video joyinda")


@router.message(F.voice)
async def voice_handler(message: Message, bot: Bot):

    await bot.download(
        file=message.voice,
        destination=f"dododo/vovo/{message.voice.file_unique_id}.ogg"
    )

    await message.reply("voice o'tirdim bo'ldi tashama indi")

