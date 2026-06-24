# Python Asyncio Learning

This is my simple practice project for learning Python `asyncio`.

I used a cafe order example in all files. It helped me understand the difference between normal code, async code, tasks, threads, and processes.

## Setup

Install the required packages:

```bash
pip install -r requirements.txt
```

Run any example like this:

```bash
python 01_sync_sequential_orders.py
```

## Files

### 1. `01_sync_sequential_orders.py`

This is a normal synchronous Python program.

First, it prepares tea for 1 second. After the tea is ready, it prepares coffee for 2 seconds. Both jobs run one after another, so the total time is about 3 seconds.

What I learned: normal Python code waits for one job to finish before starting the next job.

### 2. `02_async_but_sequential_orders.py`

This file uses `async` and `await`, but the orders still run one after another.

Calling an async function creates a coroutine. It does not start automatically. The code waits for tea first and then waits for coffee, so it still takes about 3 seconds.

What I learned: only adding `async` does not make the program concurrent.

### 3. `03_concurrent_cafe_tasks.py`

This file uses `asyncio.create_task()` to start tea and coffee together.

Tea takes 1 second and coffee takes 2 seconds. Because both tasks run at the same time, the total time is about 2 seconds instead of 3 seconds.

What I learned: `create_task()` allows async jobs to run concurrently.

### 4. `04_await_order_vs_task_order.py`

Tea and coffee are started together, but the code waits for the coffee result first.

Tea still finishes first because it needs only 1 second. We collect its result later. This shows that tasks keep running even if we await them in a different order.

What I learned: await order controls when we collect results, not which task finishes first.

### 5. `05_blocking_sleep_mistake.py`

This file contains a mistake on purpose. It uses `time.sleep()` inside an async function.

`time.sleep()` blocks the event loop. The other task cannot run during that time, so both orders take about 3 seconds.

In async code, we should normally use:

```python
await asyncio.sleep(seconds)
```

What I learned: blocking code can stop all async tasks.

### 6. `06_threads_and_processes.py`

Sometimes we need to use a blocking function inside an async program.

`asyncio.to_thread()` moves blocking work to a thread. Threads are useful for file operations, database calls, and older libraries that do not support async.

`ProcessPoolExecutor` runs work in separate processes. Processes are useful for CPU-heavy work such as large calculations or image processing.

What I learned: threads are useful for blocking input/output work, and processes are useful for CPU-heavy work.

### 7. `07_gather_and_taskgroup.py`

This file shows two ways to manage multiple async jobs.

`asyncio.gather()` runs many coroutines and returns their results together.

`asyncio.TaskGroup` also manages many tasks. If one task fails, it cancels the other tasks safely. `TaskGroup` needs Python 3.11 or newer.

What I learned: `gather()` and `TaskGroup` make it easier to manage many async tasks.

## Simple Summary

- Normal code runs one job after another.
- `async` alone does not make jobs concurrent.
- `asyncio.create_task()` starts concurrent tasks.
- Use `asyncio.sleep()` instead of `time.sleep()` in async code.
- Use threads for blocking input/output work.
- Use processes for CPU-heavy work.
- Use `gather()` or `TaskGroup` to manage many tasks.
