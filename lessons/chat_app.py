type TupleList = list[tuple[str, str | None]]
type History = list[dict[str, str]]

raw_messages: TupleList = [
    ("user", "  Hi  "),
    ("assistant", "Hello!"),
    ("user", None),
    ("user", "   "),
    ("user", "What is RAG?"),
]

# FIND THE BROKEN MESSAGE

def is_valid(text: str | None) -> bool:
    return not (text is None or text.strip() == "")

# SAVE THE GOOD MESSAGES
def add_message(history: History, role: str, content: str) ->list[dict[str, str]]:
    copied_history = history.copy()
    copied_history.append({'role': role, 'content': content.strip()})
    return copied_history


history = []
skipped = 0

for role, content in raw_messages:
    if is_valid(content):
         history = add_message(history, role, content)
    else:
        skipped +=1

print(f"Skipped: {skipped}")
    

# COUNT ROLES
def last_messages(history: History, limit: int = 3) -> list[str]:
    if limit <= 0:
        return []
    return history[-limit:]

def count_roles(history: History) -> dict[str, int]:
    role_based_message_count: dict[str, int] = {}

    for message in history:
        role = message['role']
        role_based_message_count[role] = role_based_message_count.get(role, 0) + 1

    return role_based_message_count


print(f"Roles: {count_roles(history)}")

for message in last_messages(history, limit=2):
    print(f"{message['role']}: {message['content']}")



