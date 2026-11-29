import os
import sys
import types

os.environ.setdefault("GOOGLE_API_KEY", "dummy-key")

fake_dotenv = types.ModuleType("dotenv")
fake_dotenv.load_dotenv = lambda: None
sys.modules.setdefault("dotenv", fake_dotenv)

fake_prompts = types.ModuleType("langchain_core.prompts")
class _ChatPromptTemplate:
    @staticmethod
    def from_messages(messages):
        return messages
class _MessagesPlaceholder:
    def __init__(self, variable_name):
        self.variable_name = variable_name
fake_prompts.ChatPromptTemplate = _ChatPromptTemplate
fake_prompts.MessagesPlaceholder = _MessagesPlaceholder
sys.modules.setdefault("langchain_core.prompts", fake_prompts)

fake_runnables = types.ModuleType("langchain_core.runnables")
class _RunnablePassthrough:
    @staticmethod
    def assign(**kwargs):
        return kwargs
fake_runnables.RunnablePassthrough = _RunnablePassthrough
sys.modules.setdefault("langchain_core.runnables", fake_runnables)

fake_parsers = types.ModuleType("langchain_core.output_parsers")
class _StrOutputParser:
    pass
fake_parsers.StrOutputParser = _StrOutputParser
sys.modules.setdefault("langchain_core.output_parsers", fake_parsers)

fake_google = types.ModuleType("langchain_google_genai")
class _ChatGoogleGenerativeAI:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs
fake_google.ChatGoogleGenerativeAI = _ChatGoogleGenerativeAI
sys.modules.setdefault("langchain_google_genai", fake_google)

fake_memory = types.ModuleType("langchain.memory")
class _ConversationSummaryBufferMemory:
    def __init__(self, *args, **kwargs):
        self.moving_summary_buffer = None
    def load_memory_variables(self, x):
        return {"history": []}
    def save_context(self, inputs, outputs):
        return None
fake_memory.ConversationSummaryBufferMemory = _ConversationSummaryBufferMemory
sys.modules.setdefault("langchain.memory", fake_memory)

from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary():
    assert summary_lines("საუბრის მოკლე შეჯამება") == [
        "\n--- მიმდინარე საუბრის ისტორია ---",
        "საუბრის მოკლე შეჯამება",
    ]
