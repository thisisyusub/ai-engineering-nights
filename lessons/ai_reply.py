reply = "  Hello Kanan!  "
tokens_used = 120
token_limit = 1000

if reply is None:
    print('Error: no reply from the model')
elif reply.strip() == "":
    print('The model returned an empty reply')
elif tokens_used > token_limit:
    print(f'Warning: over the limit by {tokens_used - token_limit} tokens')
else:
    print(reply.strip())
    print(f'Used {tokens_used} of {token_limit} tokens')
