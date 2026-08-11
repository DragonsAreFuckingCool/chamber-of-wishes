from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Wish(BaseModel):
    name: str
    url: Optional[str | None] = None
    #lav id

class List(BaseModel):
    name: str
    wishes: list[Wish]

list = List(name = 'ønskeliste', wishes = [])



@app.get("/wishes")
def wish():
    return list


@app.post("/wishes")
def createwish(wish: Wish):
    list.wishes.append(wish)
    return wish

#lav. nyt endpoint der går ind på et ønske - bare get

# vi laver en post der omdøber bagefter weee

# noget nyt