from fastapi import FastAPI
from middleware.logger import RequestLoggingMiddleware # middleware.logger gives the file logger.py stored in middleware folder in our system request logging middleware is the class created by us
from fastapi.middleware.cors import CORSMiddleware
from auth.dependancies import get_current_user

def configure_middleware(app: FastAPI) -> None:
    """
    Register ASGI middleware. Last added is outermost (runs first on the request path).

    Stack (request): CORS -> request logging -> process time -> routes.
    """
    #app.add_middleware(ProcessTimeMiddleware)
    app.add_middleware(RequestLoggingMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["X-Process-Time"],
    )