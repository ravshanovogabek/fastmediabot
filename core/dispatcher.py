from handlers.start import start_router
from handlers.admin import admin_router
from handlers.download import download_router

def setup_routers(dp):
    dp.include_router(start_router)
    dp.include_router(admin_router)   # 🔥 MUHIM
    dp.include_router(download_router)