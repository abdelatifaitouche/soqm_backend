from contextlib import asynccontextmanager, AsyncExitStack
from fastapi import FastAPI
from src.infra.db.lifecycle import async_database
from src.api.router import router as api
from fastapi.middleware.cors import CORSMiddleware
from src.api.exceptions_handlers import register_exception_handlers
from src.api.middlewares.logging import request_logging_middleware
from src.core.logging import setup_logging
from src.infra.db.models import *
from src.api.app_resources import AppResources


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncExitStack() as stack:
        print("APP STARTING ..............")
        session_factory = await stack.enter_async_context(async_database())
        app.state.resources = AppResources(
            session_factory=session_factory,
        )

        yield
        print("APP STOPPPING ..................")


def create_app() -> FastAPI:
    origins = [
        "http://localhost:5173",
        "http://localhost",
    ]

    setup_logging()

    app = FastAPI(title="SOQM", version="v1", lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.middleware("http")(request_logging_middleware)

    register_exception_handlers(app)

    app.include_router(api)
    return app
