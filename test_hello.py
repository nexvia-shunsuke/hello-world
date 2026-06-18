from hello import greet

def test_greet_world():
    assert greet("World") == "Hello, World!"

def test_greet_name():
    assert greet("Shunsuke") == "Hello, Shunsuke!"
