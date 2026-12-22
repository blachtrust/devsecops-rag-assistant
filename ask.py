import sys
from rag_pipeline import build_prompt

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "What does least privilege mean?"
    prompt = build_prompt(question, k=3)
    print("=" * 60)
    print("PROMPT THAT WOULD BE SENT TO THE LLM:")
    print("=" * 60)
    print(prompt)
