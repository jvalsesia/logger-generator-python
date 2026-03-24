# logger-generator-python

A Python load generator that simulates concurrent clients sending log messages over TCP. Designed to stress-test or feed log-processing servers (e.g., a Rust-based log aggregator).

## What it does

Spawns 50 threads, each opening a TCP connection to `127.0.0.1:4000` and sending 1,000 sequential log messages — for a total of **50,000 messages** per run.

Each message follows the format:

```
Client-<id> | Log sequence <n>
```

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (package manager)

## Running

```bash
uv run python main.py
```

Make sure a TCP server is listening on port `4000` before running.

## Project related
https://github.com/jvalsesia/logger-aggregator