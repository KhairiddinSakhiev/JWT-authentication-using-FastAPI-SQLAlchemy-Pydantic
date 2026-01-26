from fastapi import FastAPI
from accounts.views import auth
from .middlewares import *
from starlette.middleware.cors import CORSMiddleware


origins = [
    "http://localhost:3000",
    "https://your-frontend-domain.com",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.middleware("http")(request_proccess_time_middleware)
app.add_middleware(RequestProccessTime)
app.include_router(auth, prefix="/auth", tags=["accounts"])


