from typing import Annotated, Optional

from fastapi import Depends, FastAPI, HTTPException, Path
from pydantic import BaseModel


app = FastAPI()


class Wish(BaseModel):
    name: str
    url: Optional[str | None] = None
    wish_id: int
    satus: Optional[bool | None] = None #reservation status

class List(BaseModel):
    name: str
    wishes: list[Wish]

#these are hardcoded for testing
list = List(name = 'ønskeliste', wishes = [])

fake_wish_db = [{"wish_name": "Dragon"}, {"wish_name": "Eternal Love"}, {"wish_name": "Cake"}]




@app.get("/wishes")
def wish():
    return list

#make new wish
@app.post("/wishes")
def createwish(wish: Wish):
    list.wishes.append(wish)
    return wish

#lav. nyt endpoint der går ind på et ønske - bare get
@app.get("/wishes/{wish_id}")
def get_wish(wish_id: int):
    for w in list.wishes:
        if w.wish_id == wish_id:
            return w

#i hope this works
@app.delete("/wishes")
def delete_wish(wish: Wish):
    list.wishes.remove(wish)
    return wish

#update wish - i also dont understand this 
# @app.put("/wishes/{wish_id}")
# async def update_wish(wish_id: int, wish: Wish, q: str | None = None):
#     result = {"wish_id": wish_id, **wish.model_dump()}
#     if q:
#         result.update({"q": q})
#     return result

#reserve wish
@app.put("/wishes/{wish_id}")
async def reserve_wish(wish_id: int):
    for wish in list.wishes:
        if wish.wish_id == wish_id:
            if wish.satus == True:
                return {"message": f"This wish has already been reserves *side-eye"}
            else:
                wish.satus = True
                return {"message": f"Wish has been reserves *exitement noices"}






#i dont understand this - it is just from the fastAPI website 
@app.get("/wishes/")
async def read_wishes(q: str | None = None):
    results = {"wishes": [{"wish_id": "Foo"}, {"wish_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

#tried to delete from DB 
@app.delete("/wishes/{wish_id}")
def delete_wish_from_db(wish_id: int):
    if wish_id not in fake_wish_db: # the is no id's in the database but we fix this later bois
        raise HTTPException(status_code=404, detail="Wish does not exist (:")
    removed_wish = fake_wish_db.pop(wish_id)
    return {"message": f"The wish has been defenestrated {removed_wish}"}





# vi laver en post der omdøber bagefter weee

# noget nyt