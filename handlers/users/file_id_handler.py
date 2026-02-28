from aiogram import Router, F
from aiogram.types import Message

router = Router()

db = {}
cnt = 100


@router.message(F.photo | F.video | F.document)
async def file_id_handler(message: Message):
    global cnt

    if message.photo:
        fileid = message.photo[-1].file_id
        filetype = "photo"

    elif message.video:
        fileid = message.video.file_id
        filetype = "video"

    elif message.document:
        fileid = message.document.file_id
        filetype = "document"

    else:
        return

    db[str(cnt)] = {
        "fileid": fileid,
        "filetype": filetype,
    }

    await message.answer(
        f"✅ Fayl qabul qilindi\n\n"
        f"🆔 File ID: {fileid}\n"
        f"🔑 Saqlash kodi: {cnt}\n\n"
        f"Faylni olish uchun shu kodni botga yozing."
    )

    cnt += 1


@router.message(F.text)
async def send_file_handler(message: Message):
    kod = message.text.strip()

    if kod not in db:
        await message.answer("❌ Bu kodga hech qanday fayl yo‘q.")
        return

    fileid = db[kod]["fileid"]
    filetype = db[kod]["filetype"]

    if filetype == "photo":
        await message.answer_photo(
            photo=fileid,
            caption=f"📷 Bu {kod} kodga tegishli fayl"
        )

    elif filetype == "video":
        await message.answer_video(
            video=fileid,
            caption=f"🎬 Bu {kod} kodga tegishli fayl"
        )

    elif filetype == "document":
        await message.answer_document(
            document=fileid,
            caption=f"📄 Bu {kod} kodga tegishli fayl"
        )
