from detector import detect_destination


def test_detect_singapore_lower():
    assert detect_destination("I want to go to Singapore") == "singapore"


def test_detect_none():
    assert detect_destination("") == ""
