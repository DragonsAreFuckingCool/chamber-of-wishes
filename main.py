from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Wish(BaseModel):
    name: str

wishes = [Wish(name='Dragon')]

@app.get("/wishes")
def wish():
    return wishes

@app.post("/wishes")
def createwish(wish: Wish):
    wishes.append(wish)
    return wish