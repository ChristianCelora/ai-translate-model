from src.tokenizer.vocabulary import create_vocabulary_from_tokens

def test_create_vocabulary_from_tokens():
    tokens = ["world", "hello", "hello"]
    vocabulary = create_vocabulary_from_tokens(tokens)
    assert vocabulary == {"hello": 0, "world": 1}