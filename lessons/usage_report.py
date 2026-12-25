requests = [
    {"user": "Ali", "model": "small", "tokens": 120},
    {"user": "Leyla", "model": "large", "tokens": 900},
    {"user": "Ali", "model": "large", "tokens": 600},
    {"user": "Murad", "model": "small"},
    {"user": "Leyla", "model": "small", "tokens": 80},
]
prices = {"small": 0.5, "large": 4.0}    # AZN per 1000 tokens

failed = 0
total_cost = 0
user_reports: dict[str, dict[str, int]] = {}
unique_users: set[str] = set()
top_user_name: str | None = None
top_token_usage = 0

for request in requests:
    tokens = request.get("tokens")
    user = request["user"]
    model =  request["model"]

    unique_users.add(user)

    if(tokens is None):
        failed +=1
        continue

    current_user = user_reports.get(user, {})
    current_tokens = current_user.get("tokens", 0)
    current_cost = current_user.get("cost", 0)

    new_cost = tokens / 1000 * prices[model]

    user_reports[user] = {
        "tokens": current_tokens + tokens,
        "cost": current_cost + new_cost,
    }

print(f'Requests: {len(requests)}')
print(f'Failed: {failed}')
print(f'Unique users: {len(unique_users)}')

for name, report in user_reports.items():
    tokens = report["tokens"]

    print(f'{name}: {tokens} tokens')
    total_cost += report["cost"]
    if tokens > top_token_usage:
        top_token_usage = tokens
        top_user_name = name

if top_user_name is None:
    print("Top user: none")
else:
    print(f'Top user: {top_user_name} ({top_token_usage})')

print(f'Cost: {total_cost:.2f} AZN')



