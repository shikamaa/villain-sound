from fastapi import APIRouter

auth_router = APIRouter(prefix="api/v1/")

@auth_router.get("/me")
def auth_home():
    return 200