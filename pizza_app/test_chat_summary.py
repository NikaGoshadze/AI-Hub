import importlib
import sys
import types


class FakeMemory:
    def __init__(self, *args, **kwargs):
        self.moving_summary_buffer = ""


def load_chat_summary_module(monkeypatch):
    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.load_dotenv = lambda: None
    monkeypatch.setitem(sys.modules, "dotenv", fake_dotenv)

    fake_prompts = types.ModuleType("langchain_core.prompts")
    fake_prompts.ChatPromptTemplate = types.SimpleNamespace(from_messages=lambda messages: messages)
    fake_prompts.MessagesPlaceholder = lambda variable_name: ("messages", variable_name)
    monkeypatch.setitem(sys.modules, "langchain_core.prompts", fake_prompts)

    fake_runnables = types.ModuleType("langchain_core.runnables")
    fake_runnables.RunnablePassthrough = types.SimpleNamespace(assign=lambda **kwargs: types.SimpleNamespace(__or__=lambda self, other: self))
    monkeypatch.setitem(sys.modules, "langchain_core.runnables", fake_runnables)

    fake_output_parsers = types.ModuleType("langchain_core.output_parsers")
    fake_output_parsers.StrOutputParser = lambda: None
    monkeypatch.setitem(sys.modules, "langchain_core.output_parsers", fake_output_parsers)

    fake_genai = types.ModuleType("langchain_google_genai")
    fake_genai.ChatGoogleGenerativeAI = lambda *args, **kwargs: object()
    monkeypatch.setitem(sys.modules, "langchain_google_genai", fake_genai)

    fake_memory_module = types.ModuleType("langchain.memory")
    fake_memory_module.ConversationSummaryBufferMemory = FakeMemory
    monkeypatch.setitem(sys.modules, "langchain.memory", fake_memory_module)

    monkeypatch.setenv("GOOGLE_API_KEY", "dummy-key")
    sys.modules.pop("pizza_app.main", None)
    sys.modules.pop("pizza_app.chat_summary", None)
    return importlib.import_module("pizza_app.chat_summary")


def test_summary_lines_for_missing_and_empty_summary(monkeypatch):
    chat_summary = load_chat_summary_module(monkeypatch)

    assert chat_summary.summary_lines("") == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]
    assert chat_summary.summary_lines(None) == ["", "[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary(monkeypatch):
    chat_summary = load_chat_summary_module(monkeypatch)

    assert chat_summary.summary_lines("პირველი შეკვეთა დასრულდა.") == [
        "",
        "--- მიმდინარე საუბრის ისტორია ---",
        "პირველი შეკვეთა დასრულდა.",
    ]


def test_summary_lines_treats_whitespace_as_populated(monkeypatch):
    chat_summary = load_chat_summary_module(monkeypatch)

    assert chat_summary.summary_lines("   ") == [
        "",
        "--- მიმდინარე საუბრის ისტორია ---",
        "   ",
    ]
