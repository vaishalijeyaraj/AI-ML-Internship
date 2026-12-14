"""Tests the agent's safety rules with a fake model, so no API is needed."""
from types import SimpleNamespace as Obj

from agent import ask, run_tool


def fake_client(expression):
    """A model that asks for the calculator again and again."""
    calls = []

    def create(**request):
        if request["tool_choice"] == "none":
            raise RuntimeError("model ignored the limit")
        calls.append(1)
        tool = Obj(id=str(len(calls)), function=Obj(
            name="calculator", arguments='{"expression": "%s"}' % expression(len(calls))))
        return Obj(choices=[Obj(message=Obj(content=None, tool_calls=[tool]))])

    return Obj(chat=Obj(completions=Obj(create=create))), calls


print("Unknown tool:", run_tool("delete_files", "{}"))
print("Bad JSON:", run_tool("calculator", "{oops"))
print("Missing argument:", run_tool("calculator", "{}"))

print("\nFive-call limit")
client, calls = fake_client(lambda n: f"{n}+1")
print(ask(client, "fake", "test"))
assert len(calls) == 5, "limit not enforced"

print("\nRepeated failed call")
client, calls = fake_client(lambda n: "1/0")
ask(client, "fake", "test")

print("\nAll agent checks finished")
