from src.tokenizer.tokenizer import tokenize_text

def test_tokenize_text():
    text = "Hello, world!"
    tokens = tokenize_text(text)
    assert tokens == ["Hello,", "world!"]