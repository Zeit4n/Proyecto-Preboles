from fastapi import FastAPI
from app.routers import pronosticos, ubicaciones
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title = "API Préboles",
    description = "API REST para consultar las probabilidades de ocurrencia de arrebol",
    version = "1.0.0"
)

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(pronosticos.router)
app.include_router(ubicaciones.router)

@app.get("/")
def root():
    return "Bienvenido a la API REST de Préboles."