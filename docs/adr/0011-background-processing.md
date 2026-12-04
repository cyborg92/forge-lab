# 0011. In-process jobs first, then Redis and a worker

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Document extraction and embedding can take seconds to minutes. They must not block requests, and eventually must survive API restarts and retry safely.

## Decision
First, ingestion runs as an in-process background task driven by the document state machine. Once restarts or retries become a real problem, move to Redis and a Python worker using an established job library, without changing the state machine. Each stage is idempotent per document: re-running replaces output, never duplicates it.

## Consequences
- A simple start, with the cost that work in progress is lost on restart. Documents left mid-processing are detected at startup and marked for reprocessing.
- The later move is a change of executor, not of domain logic.

## Alternatives considered
**RabbitMQ or Kafka:** replayable event streams and routing are not needed; the requirement is job execution, retry and status.

## Revisit when
Several workers, priority queues, or cross-process event consumers are required.
