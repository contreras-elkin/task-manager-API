from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from app.services.health_service import get_health_status

router = APIRouter(tags=["Health"])

@router.get("/health")
async def health_check():
    result = await get_health_status()
    http_status = (
        status.HTTP_200_OK
        if result["status"] == "ok"
        else status.HTTP_503_SERVICE_UNAVAILABLE
    )
    return JSONResponse(content=result, status_code=http_status)