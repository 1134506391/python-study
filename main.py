from fastapi import FastAPI

from db.base import Base
from db.session import engine
from modules.items.models import Item  # noqa: F401
from modules.items.router import router as items_router
from modules.users.models import User  # noqa: F401
from modules.users.router import router as users_router
from modules.file.router import router as file_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(users_router)
app.include_router(items_router)
app.include_router(file_router)
