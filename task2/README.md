# FastAPI CRUD REST API

A production-ready FastAPI REST API implementing CRUD operations for a "Products" resource. It uses SQLite as the database engine and SQLAlchemy for Object Relational Mapping (ORM).

## Features

- **Pydantic v2 Data Validation**: Automatically validates name (`min_length=1`) and price (`gt=0`).
- **RESTful Endpoints**:
  - `POST /items`: Create a product (returns `201 Created`).
  - `GET /items`: Retrieve products with pagination support (`skip` and `limit`).
  - `GET /items/{id}`: Retrieve a specific product by ID.
  - `PUT /items/{id}`: Dynamically update a product's fields.
  - `DELETE /items/{id}`: Remove a product and receive confirmation.
- **Auto-generated Database Schema**: SQLite database is automatically generated on startup.
- **Postman Collection**: Includes pre-configured testing scripts under `product_api_collection.json`.

---

## Directory Structure

```text
fastapi-crud/
├── app/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── main.py
├── product_api_collection.json
└── README.md
```

---

## Getting Started

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Setup Virtual Environment

Choose one of the following methods to create and activate your virtual environment:

**Using standard python `venv`:**
```bash
# Navigate to the project root
cd fastapi-crud

# Create virtual environment
python -m venv venv

# Activate on Windows (CMD/PowerShell)
.\venv\Scripts\activate

# Activate on Linux/macOS
source venv/bin/activate
```

### 3. Install Dependencies

Install the required packages using `pip`:
```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

### 4. Run the Application

Start the FastAPI server using `uvicorn`:
```bash
uvicorn app.main:app --reload
```
The server will start on [http://127.0.0.1:8000](http://127.0.0.1:8000). You can view the interactive Swagger documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

---

## Testing with cURL

You can test the product creation endpoint using the following example `curl` statement:

```bash
curl -X POST "http://127.0.0.1:8000/items" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Mechanical Keyboard",
       "description": "RGB mechanical keyboard with brown switches",
       "price": 89.99,
       "in_stock": true
     }'
```

Response format (`201 Created`):
```json
{
  "name": "Mechanical Keyboard",
  "description": "RGB mechanical keyboard with brown switches",
  "price": 89.99,
  "in_stock": true,
  "id": 1
}
```
