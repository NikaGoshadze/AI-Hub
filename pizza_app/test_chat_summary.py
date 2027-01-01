import importlib
import sys
import types

import pytest


def load_chat_summary_module():
    sys.modules.pop("pizza_app.chat_summary", None)
    return importlib.import_module("pizza_app.chat_summary")


def test_summary_lines_for_missing_summary():
    module = load_chat_summary_module()
    assert module.summary_lines(None) == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_empty_summary():
    module = load_chat_summary_module()
    assert module.summary_lines("") == ["\n[System: ჯერ საუბრის ისტორია არ არის.]"]


def test_summary_lines_for_populated_summary():
    module = load_chat_summary_module()
    summary = "პიცა ერთი ყველით"
    assert module.summary_lines(summary) == ["\n--- მიმდინარე საუბრის ისტორია ---", summary]
