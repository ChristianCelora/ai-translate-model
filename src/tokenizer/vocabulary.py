def create_vocabulary_from_tokens(tokens: list[str]) -> dict[str, int]:
    vocabulary = {}
    sorted_tokens = sorted(tokens)
    for token in sorted_tokens:
        if token not in vocabulary:
            vocabulary[token] = len(vocabulary)
    return vocabulary