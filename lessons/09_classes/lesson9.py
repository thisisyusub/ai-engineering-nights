from dataclasses import dataclass, asdict, field

class TokenBudget:
    def __init__(self, limit: int):
        self.limit = limit
        self.used = 0

    def add(self, tokens: int) -> bool:
        if self.used + tokens > self.limit:
            return False
        self.used += tokens
        return True

    def remaining(self) -> int:
        return self.limit - self.used

budget = TokenBudget(1000)
print(budget.add(400))
print(budget.add(700))
print(budget.remaining())
print(budget.add(600))
print(budget.remaining())
#--------------------------------------------------

@dataclass
class ModelReply:
    content: str
    input_tokens: int
    output_tokens: int
    model: str = "small"

    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens

reply = ModelReply("RAG uses your documents.", 12, 8)

print(reply)
print(reply.total_tokens())
print(reply == ModelReply("RAG uses your documents.", 12, 8))
print(asdict(reply)["model"])
#--------------------------------------------------

@dataclass
class Message:
    role: str
    content: str

@dataclass
class Conversation:
    user: str
    messages: list[Message] = field(default_factory=list)

    def add(self, role: str, content: str) -> bool:
        if content.strip() == '':
            return False

        self.messages.append(Message(role=role, content=content.strip()))
        return True

first = Conversation("Leyla")
second = Conversation("Ali")

print(first.add("user", "  Hi  "))
print(first.add("user", "   "))
print(len(first.messages), len(second.messages))
print(first.messages[0])
#--------------------------------------------------

class ChatModel:
    def __init__(self, name: str):
        self.name = name

    def reply(self, prompt: str) -> str:
        raise NotImplementedError

class EchoModel(ChatModel):
    def reply(self, prompt: str) -> str:
        return f"You said: {prompt}"

class GreetingModel(ChatModel):
    def __init__(self, name: str, greeting: str):
        super().__init__(name)
        self.greeting = greeting

    def reply(self, prompt: str) -> str:
        return f'{self.greeting} {prompt}'

models = [EchoModel("echo"), GreetingModel("polite", "Dear user,")]

for model in models:
    print(f"{model.name}: {model.reply('Hi')}")




