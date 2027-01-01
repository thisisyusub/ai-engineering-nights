import asyncio
import time

class BusyModel:
    def __init__(self):
        self.running = 0
        self.most = 0

    async def ask(self, question: str) -> str:
        self.running += 1
        self.most = max(self.most, self.running)
        await asyncio.sleep(1)
        self.running -= 1
        return f"Answer to: {question}"

semaphore = asyncio.Semaphore(3)

async def ask_limited(model: BusyModel, semaphore: asyncio.Semaphore, question: str) -> str:
    async with semaphore:
        return await model.ask(question)

async def main() -> None:
    questions = [f'question {number}' for number in range(1, 10)]

    # case 1
    start = time.perf_counter()
    model1 = BusyModel()
    responses1 = await asyncio.gather(*[model1.ask(question) for question in questions])
    print(f'No limit: {time.perf_counter() - start:.1f} seconds, most at once: {model1.most}')

    # case 2
    start = time.perf_counter()
    model2 = BusyModel()
    responses2 = await asyncio.gather(*[ask_limited(model2, semaphore, question) for question in questions])
    print(f'Limit 3: {time.perf_counter() - start:.1f} seconds, most at once: {model2.most}')

asyncio.run(main())