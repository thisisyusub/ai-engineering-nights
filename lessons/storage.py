import json

def save_history(path: str, history: list[dict[str, str]]) -> None:
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(history, file, ensure_ascii=False, indent=2)

def load_history(path: str) -> list[dict[str, str]]:
    try:
        with open(path, 'r', encoding='utf-8') as file:
                return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def load_lines(path: str) -> list[str]:
    result: list[str] = []

    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                result.append(line.strip())
            return result
    except FileNotFoundError:
        return result

if __name__ == "__main__":
    print("Testing storage")