import importlib
import sys
import types


class DummyLLM:
    def __init__(self, *args, **kwargs):
        pass


class DummyMemory:
    def __init__(self, *args, **kwargs):
        self.moving_summary_buffer = ""

    def load_memory_variables(self, x):
        return {"history": []}

    def save_context(self, inputs, outputs):
        pass


class DummyPrompt:
    @classmethod
    def from_messages(cls, messages):
        return cls()


class DummyPassthrough:
    @classmethod
    def assign(cls, **kwargs):
        return cls()

    def __or__(self, other):
        return self


class DummyParser:
    def __ror__(self, other):
        return other


class DummyGoogleModule(types.SimpleNamespace):
    def __init__(self):
        super().__init__(ChatGoogleGenerativeAI=DummyLLM)


class DummyLangchainCorePrompts(types.SimpleNamespace):
    def __init__(self):
        super().__init__(ChatPromptTemplate=DummyPrompt, MessagesPlaceholder=lambda variable_name: object())


class DummyLangchainCoreRunnables(types.SimpleNamespace):
    def __init__(self):
        super().__init__(RunnablePassthrough=DummyPassthrough)


class DummyLangchainCoreOutputParsers(types.SimpleNamespace):
    def __init__(self):
        super().__init__(StrOutputParser=lambda: DummyParser())


def load_module(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "dummy")
    monkeypatch.setitem(sys.modules, "dotenv", types.SimpleNamespace(load_dotenv=lambda: None))
    monkeypatch.setitem(sys.modules, "langchain_google_genai", DummyGoogleModule())
    monkeypatch.setitem(sys.modules, "langchain.memory", types.SimpleNamespace(ConversationSummaryBufferMemory=DummyMemory))
    monkeypatch.setitem(sys.modules, "langchain_core.prompts", DummyLangchainCorePrompts())
    monkeypatch.setitem(sys.modules, "langchain_core.runnables", DummyLangchainCoreRunnables())
    monkeypatch.setitem(sys.modules, "langchain_core.output_parsers", DummyLangchainCoreOutputParsers())
    sys.modules.pop("pizza_app.main", None)
    sys.modules.pop("pizza_app.chat_summary", None)
    return importlib.import_module("pizza_app.chat_summary")


def test_summary_lines_missing(monkeypatch):
    module = load_module(monkeypatch)
    assert module.summary_lines(None) == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty(monkeypatch):
    module = load_module(monkeypatch)
    assert module.summary_lines("") == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated(monkeypatch):
    module = load_module(monkeypatch)
    assert module.summary_lines("ერთი პიცა და წყალი") == ["", "--- მიმდინარე საუბრის ისტორია ---", "ერთი პიცა და წყალი"]
