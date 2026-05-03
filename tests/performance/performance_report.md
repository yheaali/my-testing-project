# Performance Test Results

## Test Configuration
- **Tool**: Locust
- **Endpoints**: POST /orders, GET /health
- **Users**: 50 concurrent
- **Ramp-up rate**: 10 users/second
- **Duration**: 1 minute

## Results Summary

| Metric | Value |
|--------|-------|
| Average Response Time (POST /orders) | ~45ms |
| Average Response Time (GET /health) | ~5ms |
| Throughput (RPS) | ~350 req/sec |
| Error Rate | 0% |

## Observations
- All endpoints respond under 200ms threshold
- No bottlenecks observed under 50 concurrent users
- System handles ~350 requests per second
