def length_score(answer):
    words = len(answer.split())
    if 30 <= words <= 120:
        return 1.0
    elif 15 <= words < 30 or 120 < words <= 160:
        return 0.7
    else:
        return 0.4
