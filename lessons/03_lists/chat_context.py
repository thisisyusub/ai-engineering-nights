history = [
    "Hi",
    "Hello!",
    "What is RAG?",
    "It lets a model use your documents.",
    "Is it hard?",
]
new_message = "  Show me an example  "
max_messages = 4

clean_message = new_message.strip()

if clean_message == "":
    print('Nothing to send')
else:
    history.append(clean_message)
    context = history[-max_messages:]
    print(f'Sending {len(context)} of {len(history)} messages')
    print(f'Skipped: {len(history) - len(context)}')
    print(f'Greeting included: {"Hi" in context or "Hello!" in context}')
    print(f'Latest: {clean_message}')
