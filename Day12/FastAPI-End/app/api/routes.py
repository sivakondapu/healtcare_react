from fastapi import APIRouter
from app.schemas.visit import Visit
from app.services.ai_service import generate_summary

router = APIRouter()

@router.post("/api")
def consultation_summary(visit: Visit):
    return generate_summary(visit)