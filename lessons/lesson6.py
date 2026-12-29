
def clean_text(text: str) -> str:
    return text.lower().strip()

def total_tokens(input_tokens: int, output_tokens: int) -> int:
    return input_tokens + output_tokens

print(clean_text("  Hello RAG  "))
print(f"Total: {total_tokens(12, 8)}")

#-------------------------------------------------------------

def call_cost(tokens: int, price_per_1000 = 0.5) -> float:
    return tokens / 1000 * price_per_1000

def last_messages(history: list[str], limit: int = 3) -> list[str]:
    if limit <= 0:
        return []
    return history[-limit:]

print(f"{call_cost(2000):.2f}")
print(f"{call_cost(2000, price_per_1000=4.0):.2f}")

print(last_messages(["a", "b", "c", "d"]))
print(last_messages(["a", "b", "c", "d"], limit=2))

#-------------------------------------------------------------

def check_reply(reply: str | None) -> str:
    if reply is None:
        return 'no reply'

    striped_reply = reply.strip()

    if(striped_reply == ''):
        return 'empty reply'

    return striped_reply

def count_words(text: str) -> dict[str,int]:
    word_counts: dict[str, int] = {}
    words = text.split()

    for word in words:
       current_count: int =  word_counts.get(word, 0)
       word_counts[word] = current_count + 1

    return word_counts

print(last_messages(["a", "b", "c"], limit=0))
print(check_reply(None))
print(check_reply("   "))
print(check_reply("  Hello!  "))
print(count_words("ai rag ai"))

#-------------------------------------------------------------

def add_tokens(used: int, tokens: int) -> int:
    return used + tokens

def with_message(history: list[str], text: str) -> list[str]:
    new_history = history.copy()
    new_history.append(text)
    return new_history


used = 0
used = add_tokens(used, 120)
used = add_tokens(used , 80)
print(used)

history = ["Hi"]
new_history = with_message(history, "What is RAG?")
print(history)
print(new_history)