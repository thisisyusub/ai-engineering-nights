replies = ["Hello!", "", "RAG uses your documents.", "   ", "Goodbye!"]

for message in replies:
    if message.strip() == "":
        print('Empty reply')
    else:
        print(f'Reply: {message}')

print(f'Checked {len(replies)} replies')

#-------------------------------------------------------------

good_replies = []
empty_replies = 0
total_characters = 0

for reply in replies:
    cleaned_reply = reply.strip()

    if cleaned_reply== "":
        empty_replies = empty_replies + 1
    else:
        good_replies.append(cleaned_reply)  
        total_characters = total_characters + len(cleaned_reply)  

print(f'Empty: {empty_replies}')
print(f'Good replies: {good_replies}')
print(f'Total characters: {total_characters}')

#-------------------------------------------------------------

for position, reply in enumerate(good_replies, start=1):
    print(f'{position}. {reply}')

max_attempts = 3
for count in range(1, max_attempts + 1):
    print(f'Attempt {count} of {max_attempts}')

#-------------------------------------------------------------
results = [None, None, "RAG stands for retrieval-augmented generation.", "Extra answer"]

for position, item in enumerate(results, start=1):
    if item is None:
        print(f'Attempt {position} failed')
    else:
        print(f'Attempt {position} worked: {item}')
        break