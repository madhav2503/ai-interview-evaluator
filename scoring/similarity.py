from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def semantic_similarity(ans_embed, exp_embed):
    ans_embed = np.array(ans_embed).reshape(1, -1)
    exp_embed = np.array(exp_embed).reshape(1, -1)
    score = cosine_similarity(ans_embed, exp_embed)[0][0]
    return float(score) 

