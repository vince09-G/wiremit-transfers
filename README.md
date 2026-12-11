# Wiremit Transfer API

A Django REST API for managing money transfers.

## Technologies
- Python 3.13
- Django and Django REST Framework
- PostgreSQL
- Docker and Docker Compose

## Area of Focus and Reason

**Chosen area: Backend Development**

I chose to focus on backend development because I am interested in building server-side applications and working with databases and APIs. This project gave me an opportunity to apply my Django and Django REST Framework skills by developing transfer management endpoints, implementing business logic for fee calculation, validating requests and managing database operations.

I also wanted to strengthen my understanding of backend development practices through automated testing, PostgreSQL and Docker.

## Getting Started

1. Clone the repository.
2. Copy `.env.example` to `.env`.
3. Build and start the application:

```bash
docker compose up --build
```

The application runs at `http://localhost:8000`.

## API Endpoints

| Method | Endpoint | Description |

| GET | `/health/` | Check API and database |

| POST | `/transfers/` | Create a transfer |

| GET | `/transfers/{id}/` | Retrieve a transfer |

| PATCH | `/transfers/{id}/cancel/` | Cancel a pending transfer |

| GET | `/customers/{id}/transfers/` | List customer transfers |

## API Usage

### 1. Create a Transfer

**Endpoint:** `POST /transfers/`

Send the following JSON request:

```json
{
    "customerId": 1,
    "recipientId": 1,
    "amount": "100.00"
}
```

| Field | Type | Description |
|---|---|---|
| `customerId` | Integer | ID of the customer sending the transfer |
| `recipientId` | Integer | ID of the recipient receiving the transfer |
| `amount` | Decimal | Transfer amount in USD (minimum $10, maximum $1,000) |

The recipient must belong to the specified customer.

The API calculates the fee and total amount automatically and creates the transfer with a `PENDING` status.

### 2. Retrieve a Transfer

**Endpoint:** `GET /transfers/{id}/`

Example:

```text
GET /transfers/1/
```

Replace `{id}` with the transfer ID.

### 3. Cancel a Transfer

**Endpoint:** `PATCH /transfers/{id}/cancel/`

Example:

```text
PATCH /transfers/1/cancel/
```

No request body is required. Only transfers with a `PENDING` status can be cancelled.

### 4. List Customer Transfers

**Endpoint:** `GET /customers/{id}/transfers/`

Example:

```text
GET /customers/1/transfers/
```

To filter by status:

```text
GET /customers/1/transfers/?status=PENDING
```

Supported statuses are `PENDING`, `PAID`, `FAILED` and `CANCELLED`.

### 5. Check API Health

**Endpoint:** `GET /health/`

Returns the API status and checks database connectivity.

Example response:

```json
{
    "status": "ok"
}
```
## Transfer Fees

A 3% fee applies, with a minimum fee of $2.00.

Transfers must be between $10 and $1,000.

## Running Tests

```bash
docker compose exec web python manage.py test
```

## Database Files

The `database/` directory contains:
- `schema.sql` – database table definitions.
- `sample_data.sql` – sample records.
- `queries.sql` – required SQL queries.

## Future Improvements

- Add authentication and authorization.
- Integrate a real payment provider.
- Use a production-ready application server.