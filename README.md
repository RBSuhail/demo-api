# demo-api
This is fastapi project using uv

## Run locally

```bash
uv run fastapi dev main.py
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## CRUD endpoints

The API provides an in-memory `items` resource:

- `POST /items` - create an item with `name` and optional `description`
- `GET /items` - list all items
- `GET /items/{item_id}` - get one item
- `PUT /items/{item_id}` - replace an item
- `DELETE /items/{item_id}` - delete an item
