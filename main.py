from typing import Annotated, Optional

from fastapi import Depends, FastAPI, HTTPException, Path
from pydantic import BaseModel


app = FastAPI()


class Wish(BaseModel):
    name: str
    url: Optional[str | None] = None
    wish_id: int

class List(BaseModel):
    name: str
    wishes: list[Wish]

list = List(name = 'ønskeliste', wishes = [])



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
    return list.wishes[wish_id] #{"wish_id": wish_id}

@app.delete("/wishes")
def delete_wish(wish: Wish):
    list.wishes.remove(wish)
    return wish

# @app.delete("/wishes/{wish_id}")
# def delete_wish(wish_id: int):
#     if wish_id not in wish_db:
#         raise HTTPException(status_code=404, detail="Wish does not exist (:")
#     removed_wish = wish_db.pop(wish_id)
#     return {"message": f"The wish has been defenestrated {removed_wish}"}


# @app.put("/items/{item_id}")
# async def update_item(
#     item_id: Annotated[int, Path(title="The ID of the item to get", ge=0, le=1000)],
#     q: str | None = None,
#     item: Item | None = None,
# ):
#     results = {"item_id": item_id}
#     if q:
#         results.update({"q": q})
#     if item:
#         results.update({"item": item})
#     return results



# vi laver en post der omdøber bagefter weee

# noget nyt