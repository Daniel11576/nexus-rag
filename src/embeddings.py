from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

question = "How do I open a web page?"
sentences = [
    "Intent is used to launch an activity or display a web page.",
    "Use ACTION_VIEW to view a URL in the browser.",
    "A service is a background process that runs for a long time.",
    "Ugali is made from maize flour.",
]

q_vector = model.encode(question)
s_vectors = model.encode(sentences)
print("Numbers per vector:", len(q_vector))

scores = util.cos_sim(q_vector, s_vectors)[0]
for sentence, score in zip(sentences, scores):
    print(f"{score.item():.3f}  {sentence}")