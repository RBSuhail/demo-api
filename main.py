from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Demo API", version="0.1.0")


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None


class Item(ItemCreate):
    id: int


items: dict[int, Item] = {}
next_item_id = 1

@app.get("/")
def home():
    return {"message": "Cloud VM is working!"}


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate):
    global next_item_id

    new_item = Item(id=next_item_id, **item.model_dump())
    items[next_item_id] = new_item
    next_item_id += 1
    return new_item


@app.get("/items", response_model=list[Item])
def list_items():
    return list(items.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = items.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item_update: ItemCreate):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_item = Item(id=item_id, **item_update.model_dump())
    items[item_id] = updated_item
    return updated_item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    del items[item_id]
