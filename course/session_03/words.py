import asyncio
from collections.abc import AsyncIterator


async def slow_words(text: str, seconds: float = 0.2) -> AsyncIterator[str]:
    for word in text.split():
        await asyncio.sleep(seconds)
        yield f'{word} '

async def main() -> None:
    pieces: list[str] = []

    async for word in slow_words("RAG lets a model use your documents."):
        pieces.append(word)
        print(word, end="", flush=True)

    print()   
    print(f'Pieces: {len(pieces)}')

asyncio.run(main())