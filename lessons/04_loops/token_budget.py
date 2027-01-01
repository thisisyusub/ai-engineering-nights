requests = [120, 0, 300, 450, 200, 80]
budget = 900

completed = 0
remaining_budget = budget
largest = 0

for position, request in enumerate(requests, start=1):
    if request == 0:
        print(f'Request {position}: skipped')
        continue

    if request > remaining_budget:
        print(f'Request {position}: over budget')
        break

    remaining_budget -= request
    print(f'Request {position}: {request} tokens, {remaining_budget} left')
    completed +=1

    if request > largest:
        largest = request

print(f'Completed: {completed}')
print(f'Used: {budget - remaining_budget} of {budget} tokens')

if completed == 0:
    print('Largest: none')
else:
    print(f'Largest: {largest}')