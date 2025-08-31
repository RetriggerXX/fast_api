from fastapi import FastAPI
from src.account.routers.user import router as app_router


app = FastAPI(docs_url="/api/docs")
app.include_router(app_router)

@app.get("/")
def read_root():
    return {"read_root": "world!?"}



