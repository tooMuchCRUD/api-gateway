import logging
import httpx
import uuid
from fastapi import APIRouter, Request, HTTPException
from .config import ORDER_SERVICE_URL

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/checkout")
async def checkout(request: Request):
    request_id = str(uuid.uuid4())


    try:
        payload = await request.json()


        logger.info("incoming checkout request", extra={"request_id": request_id})

        async with httpx.AsyncClient() as client:

            respone = await client.post(
                f"{ORDER_SERVICE_URL}/create-order",
                json=payload,
                headers={"X-Request-ID": request_id},
            )
            
        logger.info(f"response received: {respone}")
        
        return respone.json()
    
    except Exception:
        logger.exception(
            "something went wrong", extra={"error": "checkout failed"}
        )
        raise HTTPException(
            status_code=500,
            detail="checkout failed"
        )
        
