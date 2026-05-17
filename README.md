# FastAPI + Envoy Sidecar Service Mesh Demo

This project is a minimal local demo of two FastAPI microservices using Envoy sidecars.

Services:

- `order-service`
- `payment-service`

The goal is to show how service-to-service communication can go through sidecar proxies instead of direct app-to-app calls.

## Architecture

```text
POST localhost:10000/orders
        |
        v
+-----------------------------+
| order-service network space |
|                             |
|  order-envoy :10000         |
|       |                     |
|       v                     |
|  order-app   :8000          |
|       |                     |
|       v                     |
|  order-envoy :15001         |
+-------|---------------------+
        |
        v
+-------------------------------+
| payment-service network space |
|                               |
|  payment-envoy :10000         |
|       |                       |
|       v                       |
|  payment-app   :8000          |
+-------------------------------+