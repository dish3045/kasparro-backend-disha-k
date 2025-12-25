from fastapi import FastAPI
from api.routes import router
from prometheus_client import make_asgi_app

app = FastAPI()
app.include_router(router)
app.mount("/metrics", make_asgi_app())
