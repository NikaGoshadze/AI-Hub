import importlib
import sys
import types


class _DummyMemory:
    def __init__(self, *args, **kwargs):
        self.moving_summary_buffer = None

    def load_memory_variables(self, x):
        return {"history": []}

    def save_context(self, inputs, outputs):
        return None


def _install_fake_dependencies(monkeypatch):
    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.load_dotenv = lambda: None
    monkeypatch.setitem(sys.modules, "dotenv", fake_dotenv)

    fake_prompts = types.ModuleType("langchain_core.prompts")

    class _FakePrompt:
        @classmethod
        def from_messages(cls, messages):
            return cls()

    class _FakeMessagesPlaceholder:
        def __init__(self, variable_name):
            self.variable_name = variable_name

    fake_prompts.ChatPromptTemplate = _FakePrompt
    fake_prompts.MessagesPlaceholder = _FakeMessagesPlaceholder
    monkeypatch.setitem(sys.modules, "langchain_core.prompts", fake_prompts)

    fake_runnables = types.ModuleType("langchain_core.runnables")

    class _FakeRunnablePassthrough:
        @classmethod
        def assign(cls, **kwargs):
            return cls()

        def __or__(self, other):
            return self

    fake_runnables.RunnablePassthrough = _FakeRunnablePassthrough
    monkeypatch.setitem(sys.modules, "langchain_core.runnables", fake_runnables)

    fake_output_parsers = types.ModuleType("langchain_core.output_parsers")

    class _FakeStrOutputParser:
        pass

    fake_output_parsers.StrOutputParser = _FakeStrOutputParser
    monkeypatch.setitem(sys.modules, "langchain_core.output_parsers", fake_output_parsers)

    fake_google = types.ModuleType("langchain_google_genai")

    class _FakeLLM:
        def __init__(self, *args, **kwargs):
            pass

    fake_google.ChatGoogleGenerativeAI = _FakeLLM
    monkeypatch.setitem(sys.modules, "langchain_google_genai", fake_google)

    fake_memory = types.ModuleType("langchain.memory")
    fake_memory.ConversationSummaryBufferMemory = _DummyMemory
    monkeypatch.setitem(sys.modules, "langchain.memory", fake_memory)


def test_summary_lines_missing_and_empty(monkeypatch):
    from pizza_app.chat_summary import summary_lines

    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated():
    from pizza_app.chat_summary import summary_lines

    assert summary_lines("პიცა შეკვეთილია") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "პიცა შეკვეთილია",
    ]
