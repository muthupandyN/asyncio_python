import asyncio
import time

# Learning: time.sleep blocks the event loop, even inside an async function.


async def prepare_order_wrongly(drink, preparation_time):
    print(f"Preparing {drink}...")
    time.sleep(preparation_time)  # Intentional mistake: use await asyncio.sleep instead.
    print(f"{drink} is ready")
    return f"{drink} served"


async def main():
    tea_task = asyncio.create_task(prepare_order_wrongly("tea", 1))
    coffee_task = asyncio.create_task(prepare_order_wrongly("coffee", 2))
    return [await tea_task, await coffee_task]


if __name__ == "__main__":
    start_time = time.perf_counter()
    print(asyncio.run(main()))
    print(f"Finished in {time.perf_counter() - start_time:.2f} seconds")
