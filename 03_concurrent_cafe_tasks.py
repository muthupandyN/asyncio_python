import asyncio
import time

# Learning: create_task starts both orders concurrently. Total time is about 2 seconds.


async def prepare_order(drink, preparation_time):
    print(f"Preparing {drink}...")
    await asyncio.sleep(preparation_time)
    print(f"{drink} is ready")
    return f"{drink} served"


async def main():
    tea_task = asyncio.create_task(prepare_order("tea", 1))
    coffee_task = asyncio.create_task(prepare_order("coffee", 2))

    tea = await tea_task
    coffee = await coffee_task
    return [tea, coffee]


if __name__ == "__main__":
    start_time = time.perf_counter()
    print(asyncio.run(main()))
    print(f"Finished in {time.perf_counter() - start_time:.2f} seconds")
