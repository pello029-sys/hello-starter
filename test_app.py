from app import greet, STYLES


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_custom_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_formal():
    assert greet("Alice", "formal") == "Good day, Alice. How do you do?"


def test_greet_casual():
    assert greet("Bob", "casual") == "Hey Bob, what's up?"


def test_greet_excited():
    assert greet("Charlie", "excited") == "OMG Charlie!!! SO GREAT TO SEE YOU!!!"


def test_greet_unknown_style_falls_back():
    assert greet("Dave", "unknown") == "Hello, Dave!"


def test_all_styles_have_name_placeholder():
    for style, template in STYLES.items():
        assert "{name}" in template, f"Style '{style}' missing {{name}} placeholder"
