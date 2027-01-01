import time
import asyncio

def read_slowly(name: str) -> str:
    time.sleep(1)
    return f"{name} loaded"

async def load_bad(name: str) -> str:
    return read_slowly(name)

async def load_good(name: str) -> str:
    result = await asyncio.to_thread(read_slowly, name)
    return result

async def main() -> None:
    pdfs = ["a.pdf", "b.pdf", "c.pdf"]
    start = time.perf_counter()
    await asyncio.gather(*[load_bad(name) for name in pdfs])
    print(f'Bad: {time.perf_counter() - start:.1f} seconds')

    start = time.perf_counter()
    await asyncio.gather(*[load_good(name) for name in pdfs])
    print(f'Good: {time.perf_counter() - start:.1f} seconds')

asyncio.run(main())