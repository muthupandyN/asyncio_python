import asyncio
import time
from concurrent.futures import ProcessPoolExecutor

# Learning: move blocking work away from the event-loop thread.


def prepare_order_blocking(drink, preparation_time):
    print(f"Preparing {drink}...", flush=True)
    time.sleep(preparation_time)
    print(f"{drink} is ready", flush=True)
    return f"{drink} served"


async def main():
    # Threads suit blocking I/O such as file, database, or older library calls.
    tea_task = asyncio.create_task(
        asyncio.to_thread(prepare_order_blocking, "tea", 1)
    )
    coffee_task = asyncio.create_task(
        asyncio.to_thread(prepare_order_blocking, "coffee", 2)
    )
    thread_results = await asyncio.gather(tea_task, coffee_task)
    print(f"Thread results: {thread_results}")

    # Processes suit CPU-heavy calculations that would block the event loop.
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as executor:
        tea = loop.run_in_executor(executor, prepare_order_blocking, "tea", 1)
        coffee = loop.run_in_executor(executor, prepare_order_blocking, "coffee", 2)
        process_results = await asyncio.gather(tea, coffee)

    print(f"Process results: {process_results}")


if __name__ == "__main__":
    t1 = time.perf_counter()

    asyncio.run(main())

    t2 = time.perf_counter()
    print(f"Finished in {t2 - t1:.2f} seconds")
