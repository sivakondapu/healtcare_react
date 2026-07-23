from fastapi import APIRouter, Depends
from fastapi_clerk_auth import HTTPAuthorizationCredentials
from app.schemas.visit import Visit
from app.services.ai_service import generate_summary
from app.dependencies.auth import clerk_guard  # 👈 import here

router = APIRouter()

@router.post("/api")
def consultation_summary(
    visit: Visit
    # ,
    # creds: HTTPAuthorizationCredentials = Depends(clerk_guard)  # 👈 add this
):
    # print("ENTERED /api ROUTE")
    # print("CREDS IS NONE:", creds is None)

    # if creds is None:
    #     raise HTTPException(status_code=401, detail="Token missing or invalid")

    # print("DECODED CLAIMS:", creds.decoded)
    # user_id = creds.decoded.get("sub")
    # print("USER ID:", user_id)
    

    return generate_summary(visit)