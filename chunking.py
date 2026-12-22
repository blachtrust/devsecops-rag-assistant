def load_chunks(path, chunk_size=150, overlap=30):
    with open(path, "r") as f:
        text = f.read()
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    chunks, current = [], ""
    for line in lines:
        if len(current) + len(line) > chunk_size and current:
            chunks.append(current.strip())
            current = current[-overlap:] + " " + line
        else:
            current += " " + line
    if current.strip():
        chunks.append(current.strip())
    return chunks

if __name__ == "__main__":
    chunks = load_chunks("knowledge_base.txt")
    for i, c in enumerate(chunks):
        print(f"[{i}] {c}\n")
