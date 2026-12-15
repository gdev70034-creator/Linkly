
# Linkly - URL Shortener

Linkly is a simple URL shortener built using Python, FastAPI, and PostgreSQL.

It allows users to convert long URLs into short, easy-to-share links.

## Features

- Shorten long URLs
- Store URLs in PostgreSQL
- Redirect short links to their original URLs
- Simple web interface

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- HTML
- CSS
- JavaScript

## Project Setup

1. Clone or download this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a PostgreSQL database named `Linkly`.
5. Create a `.env` file in the project folder:

   DB_PASSWORD=your_postgres_password

6. Start the application:

   uvicorn main:app --reload

7. Open http://127.0.0.1:8000 in your browser.

## Author

Dev Gupta
