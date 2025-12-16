import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
from app.embeddings import load_vector_store
from app.rag import rag_recommend

index, df = load_vector_store()
test_df = pd.read_csv("data/test.csv")

rows = []

for _, row in test_df.iterrows():
    query = row["query"]
    results = rag_recommend(query, index, df, k=10)

    for r in results:
        rows.append({
            "Query": query,
            "Assessment_url": r["url"]
        })

pd.DataFrame(rows).to_csv("data/sindhu_kodati.csv", index=False)
print("✅ Predictions saved")
