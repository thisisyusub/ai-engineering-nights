import asyncio

async def write_answer() -> None:
    try:
        for number in range(1, 6):
            await asyncio.sleep(1)
            print(f"word {number}")
    finally:
        print("Cleaned up")


async def main() -> None:
    task = asyncio.create_task(write_answer())    # starts in the background
    await asyncio.sleep(2.5)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("Stopped by the user")


asyncio.run(main())