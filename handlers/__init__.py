from aiogram import Router

from .users.start import router as start_router
from .users.help import router as help_router
from .users.echo import router as echo_router
from .users.file_download import router as file_download_router
from .users.send_file_handler import router as send_file_handler
from .users.file_id_handler import router as file_id_handler
from .users.inline_mode_handler import router as inline_mode_handler
router = Router()

router.include_router(start_router)
router.include_router(help_router)
router.include_router(file_id_handler)
router.include_router(inline_mode_handler)
router.include_router(file_download_router)
router.include_router(send_file_handler)
router.include_router(echo_router)
