import asyncio
import time

# Learning: gather and TaskGroup manage collections of concurrent work.


async def prepare_order(drink, preparation_time):
    await asyncio.sleep(preparation_time)
    return f"{drink} served"


async def main():
    orders = [("tea", 1), ("coffee", 2), ("juice", 0.5)]

    gather_results = await asyncio.gather(
        *(prepare_order(drink, seconds) for drink, seconds in orders)
    )
    print(f"gather results: {gather_results}")

    # TaskGroup waits for every task and cancels sibling tasks when one fails.
    async with asyncio.TaskGroup() as tg:
        tasks = [
            tg.create_task(prepare_order(drink, seconds))
            for drink, seconds in orders
        ]
    print(f"TaskGroup results: {[task.result() for task in tasks]}")


if __name__ == "__main__":
    start_time = time.perf_counter()
    asyncio.run(main())
    print(f"Finished in {time.perf_counter() - start_time:.2f} seconds")
