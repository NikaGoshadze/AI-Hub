import sys
import types
import unittest
from unittest.mock import patch


class _DummyMemory:
    def __init__(self, *args, **kwargs):
        self.moving_summary_buffer = ""

    def load_memory_variables(self, x):
        return {"history": []}

    def save_context(self, inputs, outputs):
        return None


class _DummyChain:
    def __or__(self, other):
        return self

    def invoke(self, inputs):
        return "stubbed response"


class _DummyPrompt:
    @classmethod
    def from_messages(cls, messages):
        return _DummyChain()


class _DummyRunnablePassthrough:
    @classmethod
    def assign(cls, **kwargs):
        return _DummyChain()


class _DummyOutputParser:
    pass


class _DummyLLM:
    def __init__(self, *args, **kwargs):
        pass


sys.modules.setdefault("dotenv", types.SimpleNamespace(load_dotenv=lambda: None))
sys.modules.setdefault(
    "langchain_core.prompts",
    types.SimpleNamespace(ChatPromptTemplate=_DummyPrompt, MessagesPlaceholder=lambda variable_name: ("placeholder", variable_name)),
)
sys.modules.setdefault(
    "langchain_core.runnables",
    types.SimpleNamespace(RunnablePassthrough=_DummyRunnablePassthrough),
)
sys.modules.setdefault(
    "langchain_core.output_parsers",
    types.SimpleNamespace(StrOutputParser=_DummyOutputParser),
)
sys.modules.setdefault(
    "langchain_google_genai",
    types.SimpleNamespace(ChatGoogleGenerativeAI=_DummyLLM),
)
sys.modules.setdefault(
    "langchain.memory",
    types.SimpleNamespace(ConversationSummaryBufferMemory=_DummyMemory),
)


class SummaryLinesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch.dict("os.environ", {"GOOGLE_API_KEY": "dummy"}, clear=False):
            import pizza_app.chat_summary as chat_summary
            cls.chat_summary = chat_summary

    def test_summary_lines_for_missing_summary(self):
        self.assertEqual(
            self.chat_summary.summary_lines(None),
            ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
        )

    def test_summary_lines_for_empty_summary(self):
        self.assertEqual(
            self.chat_summary.summary_lines(""),
            ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]
        )

    def test_summary_lines_for_populated_summary(self):
        self.assertEqual(
            self.chat_summary.summary_lines("პიცა შეკვეთა მზადაა"),
            ["\n--- მიმდინარე საუბრის ისტორია ---", "პიცა შეკვეთა მზადაა"]
        )


if __name__ == "__main__":
    unittest.main()
