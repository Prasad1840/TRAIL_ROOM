from fastapi import APIRouter, UploadFile, File
from app.services.overlay import generate_tryon

router = APIRouter()

@router.post("/try-on")
async def try_on(
    user_image: UploadFile = File(...),
    tshirt_name: str = "tshirt1.png"
):
    output_path = generate_tryon(user_image, tshirt_name)
    return {"result": output_path}
