---
name: backend-flow-tracer
description: Use when explaining how a backend or automation system actually works end to end, especially with webhooks, queues, Redis, DBs, child processes, and IPC.
---
Explain the runtime path in order.

For every stage describe:
- entry point
- data in / data out
- side effects
- async vs sync behavior
- error handling
- retry behavior
- logging and observability gaps
