import time

# Learning: normal functions run one after another. Total time is 1 + 2 seconds.


def prepare_order(drink, preparation_time):
    """Simulate preparing one café order."""
    print(f"Preparing {drink}...")
    time.sleep(preparation_time)
    print(f"{drink} is ready")
    return f"{drink} served"


def main():
    first_order = prepare_order("tea", 1)
    print("First order fully completed")

    second_order = prepare_order("coffee", 2)
    print("Second order fully completed")

    return [first_order, second_order]


if __name__ == "__main__":
    start_time = time.perf_counter()

    completed_orders = main()
    print(completed_orders)

    end_time = time.perf_counter()
    print(f"Finished in {end_time - start_time:.2f} seconds")
