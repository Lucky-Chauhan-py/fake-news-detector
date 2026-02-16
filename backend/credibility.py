def credibility_score(text: str) -> int:
    score = 10

    if "!" in text:
        score -= 2
    if text.count("?") > 3:
        score -= 2
    if len(text.split()) < 150:
        score -= 3

    return max(score, 1)
