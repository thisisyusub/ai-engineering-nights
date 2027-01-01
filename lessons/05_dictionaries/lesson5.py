response = {
    "model": "demo-model",
    "content": "RAG uses your documents.",
    "input_tokens": 12,
    "output_tokens": 8,
}

print(f'Model: {response['model']}')
print(f'Answer: {response['content']}')
print(f'Total tokens: {response['input_tokens'] + response["output_tokens"]}')
print(f'Cached tokens: {response.get('cached_tokens', 0)}')

#-------------------------------------------------------------

settings = {"model": "demo-model", "temperature": 0.7, "debug": True}
settings["temperature"] = 0.2
settings["max_tokens"] = 500
del settings["debug"]

for key, value in settings.items():
    print(f'{key} = {value}')

usage = {"Mon": 1200, "Tue": 800, "Wed": 1500}
total = 0

for day, value in usage.items():
    total += value

    if(value > 1000):
        print(f'{day}: {value} tokens')


print(f'Total: {total}')

#-------------------------------------------------------------

topics = ["billing", "login", "billing", "refund", "login", "billing"]
counts = {}
largest = {"topic": None, "count": 0}

for topic in topics:
    counts[topic] = counts.get(topic, 0) + 1

for topic, count in counts.items():
    print(f'{topic}: {count}')

    current_largest_value = largest["count"]
    if count > current_largest_value:
        largest["topic"] = topic
        largest["count"] = count

print(f'Most common: {largest["topic"]} ({largest["count"]})')

#-------------------------------------------------------------

job_skills = {"python", "rag", "docker", "sql"}
my_skills = {"python", "kotlin", "sql"}
visitors = ["u1", "u2", "u1", "u3", "u2"]
location = ("Baku", "Azerbaijan")

print(f'Matching: {sorted(job_skills & my_skills)}')
print(f'Missing: {sorted(job_skills - my_skills)}')
print(f'Unique visitors: {len(set(visitors))}')
city, country = location
print(f'Office: {city}, {country}')