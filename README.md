# Notification System API

## Overview

A REST API built using Django and Django REST Framework to handle notification requests with structured input validation and consistent response contracts.

## Features

* Handles notification requests via a POST API
* Structured input validation for request data
* Consistent API response format with status and timestamps
* Notification lifecycle management with state transitions:

  * pending
  * sent
  * failed
* Database-backed persistence to track notification processing and outcomes
* Error handling to ensure accurate state updates across success and failure scenarios

## Tech Stack

* Django
* Django REST Framework
* PostgreSQL

## API Endpoint

**POST** `/api/send/`

### Request Body

```json
{
  "recipient": "user@example.com",
  "message": "Hello",
  "type": "email"
}
```

### Success Response

```json
{
  "status": "accepted",
  "message_id": 1,
  "timestamp": "2026-05-01T12:00:00Z"
}
```

### Error Response

```json
{
  "status": "error",
  "message": "Error message",
  "timestamp": "2026-05-01T12:00:00Z"
}
```

## Setup

1. Create a virtual environment
2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Configure environment variables

Create a `.env` file with:

```env
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
```

4. Run migrations

```bash
python manage.py migrate
```

5. Start the server

```bash
python manage.py runserver
```

## Notes

* Notification processing is simulated (console output)
* Status is stored and updated in the database during processing
