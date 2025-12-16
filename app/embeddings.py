import pandas as pd
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_vector_store():
    df = pd.read_csv("data/shl_catalog.csv")

    df["description"] = df["description"].fillna("")

    embeddings = model.encode(df["description"].tolist())
    embeddings = np.nan_to_num(embeddings).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index, df
