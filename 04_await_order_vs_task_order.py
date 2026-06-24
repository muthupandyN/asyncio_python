import asyncio
import time

# Learning: tasks run independently of the order in which we await them.


async def prepare_order(drink, preparation_time):
    print(f"Preparing {drink}...")
    await asyncio.sleep(preparation_time)
    print(f"{drink} is ready")
    return f"{drink} served"


async def main():
    tea_task = asyncio.create_task(prepare_order("tea", 1))
    coffee_task = asyncio.create_task(prepare_order("coffee", 2))

    # We await coffee first, but tea still finishes first in the background.
    coffee = await coffee_task
    print("Collected the coffee result")
    tea = await tea_task
    print("Collected the tea result")
    return [tea, coffee]


if __name__ == "__main__":
    start_time = time.perf_counter()
    print(asyncio.run(main()))
    print(f"Finished in {time.perf_counter() - start_time:.2f} seconds")
