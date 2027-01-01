import asyncio
import httpx

async def fetch_title(client: httpx.AsyncClient, post_id: int) -> str:
        response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
        response.raise_for_status()
        return response.json()["title"]

async def main() -> None:
    async with httpx.AsyncClient() as client:
        print(f"Post 1: {await fetch_title(client, 1)}")

        try:
            await fetch_title(client, 9999)
        except httpx.HTTPStatusError as error:
            print(f"Post 9999 failed: {error.response.status_code}")

asyncio.run(main())