from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.presentation.routes.user import router as user_router
from src.presentation.routes.booking import router as booking_route
from src.presentation.middlewares.auth_middleware import AuthMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(AuthMiddleware)

app.include_router(user_router)
app.include_router(booking_route)
