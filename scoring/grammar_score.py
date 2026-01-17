from textblob import TextBlob

def grammar_score(answer):
    blob = TextBlob(answer)
    polarity = blob.sentiment.polarity
    return max(0.5, min(1.0, polarity + 0.5))
