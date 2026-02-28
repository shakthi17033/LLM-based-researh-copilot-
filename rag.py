
import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

data = pd.read_csv("dataset/research_papers_dataset.csv")

texts = (data["title"] + " " + data["abstract"]).tolist()

embeddings = model.encode(texts)

index = faiss.IndexFlatL2(len(embeddings[0]))
index.add(embeddings)

def retrieve(query):
    q_emb = model.encode([query])
    _, I = index.search(q_emb, 5)

    results = []
    for i in I[0]:
        results.append(texts[i])

    return results
