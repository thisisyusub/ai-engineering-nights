from dataclasses import dataclass
import httpx
import asyncio

@dataclass
class Result:
    post_id: int
    title: str | None = None
    error: str | None = None

async def fetch_title(client: httpx.AsyncClient, post_id: int, timeout: float = 5) -> str:
        response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}", timeout=timeout)
        response.raise_for_status()
        return response.json()["title"]

async def safe_fetch(client: httpx.AsyncClient, post_id: int, timeout: float = 5) -> Result:
    try:
        title = await fetch_title(client, post_id, timeout)
        return Result(post_id=post_id, title=title)
    except httpx.HTTPStatusError as error:
        return Result(post_id, error=f'status {error.response.status_code}')
    except httpx.TimeoutException:
        return Result(post_id, error="timed out")
    except httpx.ConnectError as error:
        return Result(post_id, error="no connection")


async def main() -> None:
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            safe_fetch(client, 1),
            safe_fetch(client, 9999),
            safe_fetch(client, 2, timeout=0.001),
        )

    worked = 0   
    for result in results:
        if result.error is not None:
            print(f'{result.post_id}: failed, {result.error}')
        else:
            worked += 1
            print(f'{result.post_id}: {result.title}')
    print(f'Worked: {worked} of {len(results)}')

asyncio.run(main())