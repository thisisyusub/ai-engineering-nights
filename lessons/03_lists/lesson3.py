messages = ["Hi", "Hello! How can I help?", "What is RAG?"]

print(f'First message: {messages[0]}')
print(f'Latest message: {messages[-1]}')
print(f'Total messages: {len(messages)}')

#-------------------------------------------------------------

history = ["Hi", "Hello!"]
backup = history.copy()
history.append("What is Python?")
history.append("A programming language.")
history[0] = "Hi there"
removed = history.pop()
print(f'Removed: {removed}')
print(history)
print(backup)

#-------------------------------------------------------------

chat = ["m1", "m2", "m3", "m4", "m5", "m6"]
print(chat[0:2])
print(chat[-3:])
print(chat[1:])
print(chat[2:4])

text = "Retrieval-augmented generation explained"
preview = f"{text[:20]}..."
print(preview)

#-------------------------------------------------------------
scores = [72, 95, 58, 88, 64]
sorted_scores = sorted(scores, reverse= True)

print(f'Best: {max(scores)}')
print(f'Worst: {min(scores)}')
print(f'Average: {sum(scores) / len(scores)}')
print(f'Top 3: {sorted_scores[:3]}')
print(f'Perfect score: {100 in scores}')

#-------------------------------------------------------------
