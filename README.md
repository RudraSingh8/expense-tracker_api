# Expense Tracker API

A lightweight REST API built with **FastAPI** and **Pydantic**, developed and tested directly on Android using **Termux** and **Pydroid 3**.

## Features
- **Add Expense** (`POST /expenses`) — Validates input with Pydantic (`category` defaults to `"general"`, `amount` must be `> 0`).
- **List & Filter Expenses** (`GET /expenses` & `GET /expenses?category=food`) — Returns all expenses or filters by category using an optional query parameter.
- **Total & Count** (`GET /expenses/total`) — Returns total number of entries and sum of all amounts.
- **Single Expense Lookup** (`GET /expenses/{index}`) — Fetches an expense by index with `404 Not Found` error handling for invalid indices.

## Tech Stack
- **Python**
- **FastAPI**
- **Pydantic**
- **Uvicorn**

## Run Locally
```bash
pip install fastapi uvicorn
uvicorn main:app --reload
