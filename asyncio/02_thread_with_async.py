import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


# Normal (blocking) function, NOT a coroutine
def check_stock(item):
    print(f"Checking {item} in store...")
    time.sleep(3)  # blocking call, simulates a database query
    return f"{item} stock: 42"  # no real database, so always 42


async def main():
    loop = asyncio.get_running_loop()  # gets the current event loop

    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(
            pool,           # which executor to use
            check_stock,    # which function to run
            "masala tea",   # args passed to the function
        )
        print(result)


asyncio.run(main())