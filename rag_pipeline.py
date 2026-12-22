from retrieve import retrieve

def build_prompt(question, k=3):
    results, _ = retrieve(question, k=k)
    context = "\n".join(f"- {r}" for r in results)
    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the provided notes."

Context:
{context}

Question: {question}
Answer:"""
    return prompt

if __name__ == "__main__":
    question = "How do I stop a container running as root?"
    print(build_prompt(question))
