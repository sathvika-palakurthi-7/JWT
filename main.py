from fastapi import FastAPI
from auth.auth_routes import  router as auth_router

app=FastAPI()

app.include_router(auth_router)

@app.get("/")
def home():
    return{"message": "JWT Access Token App Running"}
