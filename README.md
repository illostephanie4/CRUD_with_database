# Products CRUD API (FastAPI + PostgreSQL)

Implements the required endpoints:

- `GET /products` — paginated list of products (`page`, `page_size` query params)
- `GET /products/{product_id}` — get a product by ID
- `POST /products` — create a new product
- `PUT /products/{product_id}` — update a product
- `DELETE /products/{product_id}` — delete a product

Product fields: `product_id`, `product_name`, `product_description`, `product_cost`,
`product_picture` (array of strings), `created_at`, `updated_at`.

## Setup

1. Create a PostgreSQL database, e.g.:
   ```sql
   CREATE DATABASE products_db;
   ```

2. Copy `.env.example` to `.env` and set your real connection string:
   ```
   DATABASE_URL=postgresql://<user>:<password>@localhost:5432/products_db
   ```

3. Install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Run the app (tables are created automatically on startup):
   ```bash
   uvicorn app.main:app --reload
   ```

5. Open the interactive docs at `http://127.0.0.1:8000/docs` to test every endpoint.

## Project structure

```
products_api/
├── app/
│   ├── main.py          # FastAPI app + startup
│   ├── database.py      # DB engine/session
│   ├── models.py        # SQLAlchemy Product model
│   ├── schemas.py       # Pydantic request/response schemas
│   ├── crud.py          # DB access functions
│   └── routers/
│       └── products.py  # /products endpoints
├── requirements.txt
├── .env.example
└── README.md
```

## Example requests

Create a product:
```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{
        "product_name": "Wireless Mouse",
        "product_description": "Ergonomic wireless mouse",
        "product_cost": 19.99,
        "product_picture": ["https://example.com/img1.jpg"]
      }'
```

List products (page 1, 5 per page):
```bash
curl "http://127.0.0.1:8000/products?page=1&page_size=5"
```