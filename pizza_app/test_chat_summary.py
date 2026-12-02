from pizza_app.chat_summary import summary_lines, SYSTEM_SUMMARY_EMPTY, SYSTEM_SUMMARY_HEADING


def test_summary_lines_returns_empty_state_for_missing_summary():
    assert summary_lines(None) == (SYSTEM_SUMMARY_EMPTY,)



def test_summary_lines_returns_empty_state_for_empty_string():
    assert summary_lines("") == (SYSTEM_SUMMARY_EMPTY,)



def test_summary_lines_returns_heading_and_summary_for_populated_summary():
    assert summary_lines("პიცის შეკვეთა დადასტურდა") == (
        SYSTEM_SUMMARY_HEADING,
        "პიცის შეკვეთა დადასტურდა",
    )
