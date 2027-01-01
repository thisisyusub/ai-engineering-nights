import asyncio
import time

async def ask_model(question: str) -> str:
    await asyncio.sleep(1)
    if "crash" in question:
        raise ConnectionError("model is offline")
    return f"Answer to: {question}"

async def safe_ask(question: str) -> str | None:
    try:
        return await ask_model(question)
    except ConnectionError:
        return None

async def main() -> None:
    start = time.perf_counter()
    questions = ["What is RAG?", "crash please", "What is MCP?"]
    results = await asyncio.gather(*[safe_ask(question) for question in questions])
    worked = 0

    for name, result in zip(questions, results):
        if result is None:
            print(f'No answer: {name}')
        else:
            print(result)
            worked +=1

    print(f'Worked {worked} of {len(results)}')
    print(f'Took: {time.perf_counter() - start:.1f} seconds')

asyncio.run(main())
