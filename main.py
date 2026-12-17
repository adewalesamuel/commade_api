from fastapi import FastAPI
from contextlib import asynccontextmanager
from starlette.exceptions import HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .db import Base, engine, SessionLocal
from .model_registry import *
from .utils.error import handle_error
from .routes.auth import route as auth_route
from .routes.admin import route as admin_route
from .routes.slot import route as slot_route
from .routes.booking import route as booking_route

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

@app.middleware("http")
async def session_middleware(request, call_next):
    session = SessionLocal()

    try:
        response = await call_next(request)
        session.commit()
        return response
    except Exception as e:
        session.rollback()
        return handle_error(request, e)
    finally:
        session.close()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_route)
app.include_router(admin_route)
app.include_router(slot_route)
app.include_router(booking_route)

app.add_exception_handler(HTTPException, handle_error)
