from search_engine.tokenizer import tokenize, use_stemming
from search_engine.index import search_query

def correct_query(query, vocab, index, limit=10):
    """Suggest close spellings of the last word, keeping the earlier words."""
    tokens = tokenize(query, False)

    if not tokens:
        return []

    kept = tokens[:-1]
    last = tokens[-1]

    distance_list = build_distance_list(last, vocab, index)

    def check_query(phrase):
        return bool(search_query(phrase, index))

    results = []
    for _, _, word in distance_list:
        phrase = " ".join(kept + [word])
        if check_query(phrase):
            results.append(phrase)
            if len(results) == limit:
                break

    return results

def best_correction(word, vocab, index):
    """Return the word if it's known, otherwise its closest known spelling,
or the word unchanged if nothing is close enough."""
    if use_stemming(word) in index:
        return word

    distance_list = build_distance_list(word, vocab, index)
    if distance_list:
        return distance_list[0][2]
    else:
        return word

def build_distance_list(word, vocab, index):
    distance_to_word = []
    max_distance = 1 if len(word) <= 4 else 2
    for candidate in vocab:
        distance = edit_distance(word, candidate)
        if distance <= max_distance:
            frequency = len(index.get(use_stemming(candidate), []))
            distance_to_word.append((distance, -frequency, candidate))

    return sorted(distance_to_word)

def edit_distance(a, b):
    length_a = len(a)
    length_b = len(b)
    dp = [[0] * (length_a + 1) for _ in range(length_b + 1)]

    for j in range(len(dp[0])):
        dp[0][j] = j

    for i in range(len(dp)):
        dp[i][0] = i

    for i in range(1, length_b+1):
        for j in range (1, length_a+1):
            diagonal = dp[i-1][j-1]
            above = dp[i-1][j]
            left = dp[i][j-1]

            if a[j-1] == b[i-1]:
                dp[i][j] = diagonal
            else:
                dp[i][j] = (1 + min(diagonal, above, left))

            if i>=2 and j>=2 and a[j-2:j][::-1] == b[i-2:i]:
                dp[i][j] = min(dp[i][j], dp[i-2][j-2] + 1)

    return dp[-1][-1]
