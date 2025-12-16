from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def infer_test_type(text):
    text = text.lower()
    if any(k in text for k in ["collaboration", "personality", "behavior", "judgement"]):
        return ["Personality & Behavior"]
    return ["Knowledge & Skills"]

def rag_recommend(query, index, df, k=10):
    q_embedding = model.encode([query]).astype("float32")
    _, indices = index.search(q_embedding, k)

    results = []
    for idx in indices[0]:
        row = df.iloc[int(idx)]
        test_type = infer_test_type(row["description"] + " " + query)

        results.append({
            "name": row["name"],
            "url": row["url"],
            "description": row["description"],
            "duration": 60,
            "remote_support": "Yes",
            "test_type": test_type
        })

    return results
