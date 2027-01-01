import asyncio

class FlakyModel:
    def __init__(self, failures: int):
        self.failures = failures
        self.calls = 0

    async def ask(self, question: str) -> str:
        self.calls += 1
        await asyncio.sleep(0.5)
        if self.calls <= self.failures:
            raise ConnectionError("model is offline")
        return f"Answer to: {question}"

async def ask_with_retry(model: FlakyModel, question: str, max_attempts: int = 3) -> str | None:
    for attempt_number in range(1, max_attempts + 1):
        try:
            return await model.ask(question)
        except ConnectionError:
            print(f'Attempt {attempt_number} failed')
    return None

async def main() -> None:
    print(await ask_with_retry(FlakyModel(2), "What is RAG?"))
    print(await ask_with_retry(FlakyModel(5), "What is MCP?"))

asyncio.run(main())