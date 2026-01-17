def generate_explanation(scores):
    explanation = []

    if scores["semantic"] > 0.75:
        explanation.append("Answer is semantically aligned with expected concepts.")
    else:
        explanation.append("Answer lacks strong conceptual alignment.")

    if scores["keyword"] > 0.6:
        explanation.append("Most key concepts were covered.")
    else:
        explanation.append("Important keywords were missing.")

    if scores["length"] >= 0.7:
        explanation.append("Answer length is appropriate.")
    else:
        explanation.append("Answer length could be improved.")

    if scores["grammar"] > 0.6:
        explanation.append("Response is clear and confident.")
    else:
        explanation.append("Response clarity needs improvement.")

    return " ".join(explanation)
