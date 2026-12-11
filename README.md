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