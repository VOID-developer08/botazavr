from aiogram import Router, F
from aiogram.types import Message, FSInputFile

router = Router()

@router.message(F.text == "Music")
async def send_music_handler(message: Message):
    # Audio fayl (musiqa) jo'natish
    music = FSInputFile("dododo/adudu/music.m4a")
    await message.answer_audio(
        audio=music,
        caption="Bu Bobomurodning ammam aytgan qo'shig'i"
    )

@router.message(F.text == "audio")
async def send_audio_handler(message: Message):
    # Ovozli xabar (voice) jo'natish
    voice = FSInputFile("dododo/adudu/voice.ogg")
    await message.answer_voice(
        voice=voice,
        caption=" (voice)"
    )

@router.message(F.text == "video")
async def send_video_handler(message: Message):
    # Video fayl jo'natish
    video = FSInputFile("dododo/vidudu/vid.mp4")
    await message.answer_video(
        video=video,
        caption="(video)"
    )