import sys
import time
import httpx
from google.genai import types
from google.genai import errors
from dotenv import load_dotenv
from google import genai
from hybrid import hybrid_ids, texts, meta
from reranking import reranker


load_dotenv()
client = genai.Client(
    http_options=types.HttpOptions(timeout=30_000))  # milliseconds
def ask_llm(prompt):
    for model_name in ("gemini-3.8-flash", "gemini-3.5-flash-lite"):
        for attempt in range(3):
            try:
                reply = client.models.generate_content(
                    model=model_name, contents=prompt)
                return f"{reply.text}\n\n(answered by {model_name})"
            except (errors.ServerError, httpx.TimeoutException):
                print(f"{model_name} is busy, retrying...")
                time.sleep(2 ** attempt)
    return "The model is unavailable right now. Please try again later."
def answer(question, k=6):
    candidates = hybrid_ids(question, 20)
    scores = reranker.predict([(question, texts[c]) for c in candidates])
    top = [c for _, c in sorted(zip(scores, candidates), reverse=True)[:k]]

    context = "\n\n".join(
        f"[{meta[c]['source']}, page {meta[c]['page']}]\n{texts[c]}" for c in top)

    prompt = f"""Answer using only the context below.
Cite the page number for each point.
If the context does not contain the answer, say "That is not in your documents."
If the context only partly answers the question, say what is missing. Never state a total unless the context shows it or all its parts.

Context:
{context}

Question: {question}"""

    sources = [(meta[c]["page"], texts[c]) for c in top]
    return ask_llm(prompt), sources
if __name__ == "__main__":
    print(answer(sys.argv[1]))