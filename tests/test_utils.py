from app.utils import clamp, format_greeting


def test_format_greeting_default():
    assert format_greeting("user") == "Hello, User!"

def test_format_greeting_custom():
    assert format_greeting(" ritu","Welcome") == "Welcome, Ritu!"

def test_clamp():
    assert clamp(5,1,10) == 5
    assert clamp(0,1,10) == 1
    assert clamp(99,1,10) == 10