import os
from collections.abc import Generator

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

app = FastAPI(title="Demo API", version="0.1.0")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://demo_user:demo_password@localhost:5432/demo_db",
)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)


class Base(DeclarativeBase):
    pass


class ItemTable(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None]


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None


class Item(ItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(engine)

@app.get("/")
def home():
    return {"message": "Cloud VM is working!"}


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    new_item = ItemTable(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@app.get("/items", response_model=list[Item])
def list_items(db: Session = Depends(get_db)):
    return db.scalars(select(ItemTable).order_by(ItemTable.id)).all()


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(ItemTable, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item_update: ItemCreate, db: Session = Depends(get_db)):
    item = db.get(ItemTable, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    item.name = item_update.name
    item.description = item_update.description
    db.commit()
    db.refresh(item)
    return item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(ItemTable, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(item)
    db.commit()
