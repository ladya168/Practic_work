from fastapi import APIRouter

from src.AI import request_to_ai
from src.DB import add_request, get_requests_to_ip

router = APIRouter(
    prefix="/request",
)


@router.post("")
async def root(request: str, ip: str):
    result = await request_to_ai(request)
    await add_request(request, ip, result)
    return {"Status": "Ok", "Result": result}

@router.get("")
async def get_all_requests(ip: str):
    result = await get_requests_to_ip(ip)
    if result:
        return {"Status": "Ok"}
    else:
        return {"Status": "Error"}

