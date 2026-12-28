# demo-api
This is a FastAPI project using uv and PostgreSQL.

## Start PostgreSQL

```bash
docker compose up -d postgres
```

The database uses these local development defaults:

- Host: `localhost`
- Port: `5432`
- Database: `demo_db`
- User: `demo_user`
- Password: `demo_password`

## Run locally

```bash
uv run fastapi dev main.py
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## CRUD endpoints

The API provides an `items` resource persisted in PostgreSQL:

- `POST /items` - create an item with `name` and optional `description`
- `GET /items` - list all items
- `GET /items/{item_id}` - get one item
- `PUT /items/{item_id}` - replace an item
- `DELETE /items/{item_id}` - delete an item
