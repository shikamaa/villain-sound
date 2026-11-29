from fastapi import FastAPI

def init_app():
    app = FastAPI(title="VillainSound",description="Just an API like SC")
    from auth.routes.auth_router import auth_router
    return app

app = init_app()