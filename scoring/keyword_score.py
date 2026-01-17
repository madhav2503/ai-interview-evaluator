def keyword_match_score(answer, keywords):
    answer = answer.lower()
    matches = sum(1 for k in keywords if k.lower() in answer)
    return matches / len(keywords)
