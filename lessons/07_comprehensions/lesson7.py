words = ["AI", "Python", "RAG"]

# 1. Rewrite it as a comprehension that gives the same result.
lengths: list[int] = [len(word) for word in words]
print(lengths)

# 2. Write a comprehension that makes every word lowercase: ['ai', 'python', 'rag']
lowered_case_words: list[str] = [word.lower() for word in words]
print(lowered_case_words)

# 3. Write a comprehension that builds these labels with an f-string: ['Topic: AI', 'Topic: Python', 'Topic: RAG']
labeled_words: list[str] = [f'Topic: {word}' for word in words]
print(labeled_words)

#-------------------------------------------------------------

scores = [72, 95, 58, 88, 64]
replies = ["  Hello!  ", "", "RAG helps.", "   "]
messages = [
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": "What is RAG?"},
]

scores_over_70 = [score for score in scores if score >= 70]
filtered_replies = [reply.strip() for reply in replies if reply.strip()]
user_messages = [message_pair['content'] for message_pair in messages if message_pair['role'] == 'user']

print(scores_over_70)
print(filtered_replies)
print(user_messages)

#-------------------------------------------------------------
usage = {"Ali": 720, "Leyla": 980, "Murad": 0}
models = ["small", "large"]

models_by_length: dict[str, int] = {model: len(model) for model in models}
print(models_by_length)

users_used_token: dict[str, int] = {user:token for user, token in usage.items() if token > 0}
print(users_used_token)

token_cost_by_user: dict[str, float] = {user: token * 2 / 1000 for user, token in usage.items()}
print(token_cost_by_user)


