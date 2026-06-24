import asyncio
import time

# Learning: async functions do not become concurrent automatically.


async def prepare_order(drink, preparation_time):
    print(f"Preparing {drink}...")
    await asyncio.sleep(preparation_time)
    print(f"{drink} is ready")
    return f"{drink} served"


async def main():
    # Calling an async function creates a coroutine; it does not start it.
    tea_order = prepare_order("tea", 1)
    coffee_order = prepare_order("coffee", 2)

    tea = await tea_order
    coffee = await coffee_order
    return [tea, coffee]


if __name__ == "__main__":
    start_time = time.perf_counter()
    print(asyncio.run(main()))
    print(f"Finished in {time.perf_counter() - start_time:.2f} seconds")
