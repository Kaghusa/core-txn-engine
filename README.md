#  Transaction Processing Engine API

## Overview

This project demonstrates a simplified transaction processing  engine  inspired by real-world fintech architectures.

It focuses on reliability, idempotency, and API-first design — critical aspects of financial systems.

## Key Features

* Transaction creation with idempotency support
* Retry mechanism for transient failures
* Transaction status lifecycle (PENDING, SUCCESS, FAILED)
* Pagination for scalable retrieval
* Health check endpoint
* Fully Dockerized setup

## API Design Considerations

This API was designed with production fintech systems in mind:

* **Idempotency-Key header** ensures safe retries from clients
* **Retry logic** simulates resilience against transient failures
* **Separation of concerns** (routes, services, models)
* **Stateless design** for horizontal scalability

## Assumptions

* Each transaction is uniquely identified by the `Idempotency-Key`
* The system simulates a payment processor (no real external integration)
* Transactions are processed synchronously for simplicity
* Currency validation is not enforced (assumed valid input)

---

## Trade-offs

* **SQLite vs PostgreSQL**: SQLite used for simplicity; not suitable for high concurrency
* **Synchronous processing**: Easier to implement but not scalable for real fintech workloads
* **Idempotency stored in DB**: In production, this would be optimized using Redis for faster lookup
* **No authentication**: Omitted to focus on core transaction logic

---

## Next Steps (Production Roadmap)

* Replace SQLite with PostgreSQL (ACID guarantees, indexing)
* Introduce Redis for idempotency and caching
* Implement async processing using Kafka or RabbitMQ
* Add authentication (OAuth2 / OpenID Connect)
* Add observability (metrics, tracing, structured logging)
* Implement reconciliation and ledger system for financial correctness


## Why This Matters

In fintech systems, correctness and reliability are more important than raw speed. This design prioritizes safe retries, clear transaction states, and predictable behavior under failure.


---

## How to run

```bash
cd core-txn-engine
docker-compose up --build
```

## API Testing (cURL)

You can also explore and test the API interactively via Swagger UI:

🔗 Swagger UI:
http://localhost:8001/docs

---

### 1. Health Check

```bash id="2j8s7y"
curl -X GET "http://localhost:8001/health"
```

Expected response:

```json id="1xv2hh"
{"status":"ok"}
```

---

### 2. Create Transaction (with Idempotency)

```bash id="7h7n6r"
curl -X POST "http://localhost:8001/transactions" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: tx-001" \
  -d '{
    "amount": 150,
    "currency": "EUR"
  }'
```

Example response:

```json id="gdxi0r"
{
  "id": "tx-001",
  "amount": 150,
  "currency": "EUR",
  "status": "SUCCESS"
}
```

---

### 3. Idempotency Test (Prevent Duplicate Transactions)

Repeat the same request:

```bash id="j9m9y3"
curl -X POST "http://localhost:8001/transactions" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: tx-001" \
  -d '{
    "amount": 150,
    "currency": "EUR"
  }'
```

Expected behavior:

* Returns the same transaction
* No duplicate is created

---

### 4. Create Another Transaction

```bash id="9y45z6"
curl -X POST "http://localhost:8001/transactions" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: tx-002" \
  -d '{
    "amount": 300,
    "currency": "USD"
  }'
```

---

### 5. Get Transactions (Pagination)

First page:

```bash id="3t4b9k"
curl -X GET "http://localhost:8001/transactions?skip=0&limit=10"
```

Next page:

```bash id="k3q7w1"
curl -X GET "http://localhost:8001/transactions?skip=10&limit=10"
```

---

### 6. Error Case (Missing Idempotency Key)

```bash id="f9w2p6"
curl -X POST "http://localhost:8001/transactions" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100,
    "currency": "EUR"
  }'
```

Expected response:

```json id="z6c1h8"
{
  "detail": "Idempotency-Key header required"
}
```

---

## Notes

* The `Idempotency-Key` header is required to ensure safe retries.
* Reusing the same key will return the same transaction (no duplication).
* Transaction status is simulated (`SUCCESS` or `FAILED`) using retry logic.
* Swagger UI provides an interactive way to test all endpoints without using cURL.

## Author
Boniface Kaghusa

