from fastapi import FastAPI
from app.routes.tryon import router as tryon_router

app = FastAPI(title="Virtual Try-On API")

app.include_router(tryon_router, prefix="/api")

@app.get("/")
def health():
    return {"status": "ok"}
