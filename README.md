# URL Shortener API

A simple URL shortening service built using **FastAPI** and **PostgreSQL**. The application provides REST APIs to create shortened URLs and redirect users to the original URLs.

## Features

- Create a shortened URL from a long URL
- Generate unique short codes
- Store URL mappings in PostgreSQL
- Redirect short URLs to their original URLs
- Validate submitted URLs using Pydantic
- Handle invalid and non-existent short URLs
- Interactive API documentation using Swagger UI
- PostgreSQL database runs using Docker Compose

## Tech Stack

- **Python 3**
- **FastAPI** – REST API framework
- **SQLAlchemy** – Database ORM
- **PostgreSQL** – Relational database
- **Pydantic** – Request validation
- **Uvicorn** – ASGI server
- **Docker Compose** – PostgreSQL container
- **Pytest** – Automated testing

## Project Structure

```text
url-shortener/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── schemas.py
│
├── tests/
│   └── test_urls.py
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Architecture

```text
Client
   |
   v
FastAPI
   |
   v
SQLAlchemy
   |
   v
PostgreSQL
```

### URL Shortening Flow

```text
POST /shorten
      |
      v
Validate URL
      |
      v
Generate unique short code
      |
      v
Store URL + short code in PostgreSQL
      |
      v
Return shortened URL
```

### Redirect Flow

```text
GET /{short_code}
      |
      v
Find short code in PostgreSQL
      |
      v
Retrieve original URL
      |
      v
HTTP 307 Redirect
      |
      v
Original URL
```

## API Endpoints

### 1. Create Short URL

**POST `/shorten`**

Creates a shortened URL from a valid long URL.

#### Request

```json
{
  "url": "https://github.com"
}
```

#### Response

**201 Created**

```json
{
  "short_code": "mbnni1",
  "short_url": "http://localhost:8000/mbnni1"
}
```

### 2. Redirect to Original URL

**GET `/{short_code}`**

Redirects the user to the original URL associated with the supplied short code.

For example:

```text
GET /mbnni1
```

redirects to:

```text
https://github.com
```

The API returns:

```text
307 Temporary Redirect
```

### 3. Invalid Short Code

If a short code does not exist:

```text
GET /doesnotexist
```

the API returns:

**404 Not Found**

```json
{
  "detail": "Short URL not found"
}
```

### 4. Invalid URL

If an invalid URL is submitted:

```json
{
  "url": "hello"
}
```

the API returns:

**422 Unprocessable Entity**

The URL is validated before the request reaches the database layer.

## Database Schema

The application uses a single PostgreSQL table named `urls`.

| Column | Type | Description |
|---|---|---|
| `id` | Integer | Primary key |
| `original_url` | String | Original long URL |
| `short_code` | String | Unique generated short code |
| `created_at` | DateTime | Record creation timestamp |

The `short_code` column has a unique constraint to prevent duplicate short codes.

## Prerequisites

Make sure the following are installed:

- Python 3
- Docker
- Docker Compose

## Setup

### 1. Clone or download the project

Navigate to the project directory:

```bash
cd url-shortener
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/url_shortener
BASE_URL=http://localhost:8000
```

An example configuration is provided in `.env.example`.

### 5. Start PostgreSQL

Run:

```bash
docker compose up -d
```

Verify that the PostgreSQL container is running:

```bash
docker ps
```

### 6. Start the FastAPI application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

## API Documentation

FastAPI provides interactive Swagger documentation automatically.

Open:

```text
http://localhost:8000/docs
```

The available endpoints can be tested directly from the Swagger UI.

## Example Usage

### Create a shortened URL

```bash
curl -X POST \
  'http://localhost:8000/shorten' \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://github.com"
  }'
```

Example response:

```json
{
  "short_code": "mbnni1",
  "short_url": "http://localhost:8000/mbnni1"
}
```

### Follow the shortened URL

Open:

```text
http://localhost:8000/mbnni1
```

The application looks up the short code in PostgreSQL and redirects to:

```text
https://github.com
```

## Testing

Run the automated tests using:

```bash
pytest
```

The tests cover the core API behavior, including successful URL creation, validation, redirection, and handling of unknown short codes.

## Error Handling

The API handles common invalid requests using appropriate HTTP status codes:

| Status Code | Meaning |
|---|---|
| `201` | Short URL created successfully |
| `307` | Temporary redirect to original URL |
| `404` | Short code not found |
| `422` | Invalid request or URL |

## Design Decisions

### Short Code Generation

The application generates a random six-character short code using letters and numbers.

A uniqueness check is performed before storing the generated code to avoid collisions.

### URL Validation

The API uses Pydantic's `HttpUrl` validation to ensure that submitted values are valid URLs.

### Database Persistence

PostgreSQL is used to persist URL mappings so that shortened URLs remain available after the FastAPI application restarts.

### Docker

PostgreSQL is provided through Docker Compose to make the project easier to set up and run consistently across environments.

## Future Improvements

The current implementation intentionally focuses on the requirements of the assignment.

Possible future improvements include:

- URL expiration
- Click analytics
- Custom short aliases
- Rate limiting
- Authentication
- Caching frequently accessed URLs
- Health and monitoring endpoints

## Author

Developed as part of the Visma internship assessment.