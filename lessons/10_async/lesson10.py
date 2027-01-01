import asyncio
import time

async def ask_model(question: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return f'Answer to: {question}'

# async def main() -> None:
#     start = time.perf_counter()
#     print(await ask_model('What is RAG?', seconds=1))
#     print(await ask_model('What is an agent?', seconds=2))
#     print(f'Took {time.perf_counter() - start:.1f} seconds')

async def main() -> None:
    start = time.perf_counter()
    result1, result2 = await asyncio.gather(
        ask_model('What is RAG?', seconds=1), 
        ask_model('What is an agent?', seconds=2),
        )
    print(result1)
    print(result2)
    print(f'Took {time.perf_counter() - start:.1f} seconds')

    start = time.perf_counter()
    questions = ["What is a token?", "What is MCP?", "What is LoRA?"]
    results = await asyncio.gather(*[ask_model(question, seconds=1) for question in questions])
    for result in results:
        print(result)
    print(f'Took {time.perf_counter() - start:.1f} seconds')

asyncio.run(main())
#--------------------------------------------------

