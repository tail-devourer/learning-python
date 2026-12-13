from fastapi import FastAPI
from pydantic import BaseModel
from hashlib import sha1
from math import sqrt

app = FastAPI()

@app.get("/")
async def root():
    return {
        "message": "Hello, World!"
    }

@app.get("/sq/of/{n}/")
async def sq_of(n: int):
    return {
        f"sq_of_{n}": n * n
    }

@app.get("/sqrt/of/")
async def sqrt_of(n: float):
    return {
        f"sqrt_of{n}": sqrt(n)
    }

class SignupModel(BaseModel):
    username: str
    password: str

@app.post("/signup/")
async def signup(cred: SignupModel):
    password = sha1(cred.password.encode()).hexdigest()
    return {
        "username": cred.username,
        "password": password
    }
