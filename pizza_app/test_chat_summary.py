import importlib
import os
import sys
import types
from unittest.mock import MagicMock

import pytest


@pytest.fixture
def main_module(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "dummy-key")

    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.load_dotenv = lambda: None
    monkeypatch.setitem(sys.modules, "dotenv", fake_dotenv)

    fake_core_prompts = types.ModuleType("langchain_core.prompts")
    fake_core_prompts.ChatPromptTemplate = MagicMock()
    fake_core_prompts.MessagesPlaceholder = MagicMock()
    monkeypatch.setitem(sys.modules, "langchain_core.prompts", fake_core_prompts)

    fake_core_runnables = types.ModuleType("langchain_core.runnables")
    fake_core_runnables.RunnablePassthrough = MagicMock()
    monkeypatch.setitem(sys.modules, "langchain_core.runnables", fake_core_runnables)

    fake_core_output_parsers = types.ModuleType("langchain_core.output_parsers")
    fake_core_output_parsers.StrOutputParser = MagicMock()
    monkeypatch.setitem(sys.modules, "langchain_core.output_parsers", fake_core_output_parsers)

    fake_google_genai = types.ModuleType("langchain_google_genai")
    fake_google_genai.ChatGoogleGenerativeAI = MagicMock()
    monkeypatch.setitem(sys.modules, "langchain_google_genai", fake_google_genai)

    fake_memory = types.ModuleType("langchain.memory")
    fake_memory.ConversationSummaryBufferMemory = MagicMock()
    monkeypatch.setitem(sys.modules, "langchain.memory", fake_memory)

    import pizza_app.chat_commands as chat_commands
    import pizza_app.chat_summary as chat_summary

    monkeypatch.setitem(sys.modules, "chat_commands", chat_commands)
    monkeypatch.setitem(sys.modules, "chat_summary", chat_summary)

    sys.modules.pop("pizza_app.main", None)
    return importlib.import_module("pizza_app.main")


from pizza_app.chat_summary import summary_lines


def test_summary_lines_missing_summary():
    assert summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_empty_summary():
    assert summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_populated_summary():
    summary = "პიცა ერთი, სასმელი მეორე"
    assert summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
