from fastapi import FastAPI
from api.routers import health, files


app = FastAPI()

app.include_router(router=health.router)
app.include_router(router=files.router)



