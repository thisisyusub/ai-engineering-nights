import httpx
import time
import asyncio

async def fetch_title(client: httpx.AsyncClient, post_id: int) -> str:
        response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
        response.raise_for_status()
        return response.json()["title"]

async def main() -> None:
    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        one_by_one_titles: list[str] = []    
        for post_id in range(1,11):
            one_by_one_titles.append(await fetch_title(client, post_id))
        print(f'One by one: {time.perf_counter() - start:.2f} seconds')

        start = time.perf_counter()
        together_titles = await asyncio.gather(*[fetch_title(client, post_id) for post_id in range(1,11)])
        print(f'Together: {time.perf_counter() - start:.2f} seconds')

        print(f'Same titles: {one_by_one_titles == together_titles}')
asyncio.run(main())