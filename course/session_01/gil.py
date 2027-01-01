import asyncio
import time


def calculate() -> int:
    total = 0
    for number in range(20_000_000):
        total += number
    return total


def wait() -> None:
    time.sleep(1)


async def measure(name: str, work) -> None:
    start = time.perf_counter()
    work()
    work()
    print(f"{name}, one by one: {time.perf_counter() - start:.1f}")

    start = time.perf_counter()
    await asyncio.gather(asyncio.to_thread(work), asyncio.to_thread(work))
    print(f"{name}, two threads: {time.perf_counter() - start:.1f}")


async def main() -> None:
    await measure("Waiting", wait)
    await measure("Calculating", calculate)


asyncio.run(main())