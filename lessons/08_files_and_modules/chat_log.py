from storage import save_history, load_history

LOG_PATH = "log.json"

logs: list[dict[str, str]] = load_history(LOG_PATH)
logs.append({"role": "user", "content": "Hi"})
save_history(LOG_PATH, logs)
print(f'Messages: {len(logs)}')