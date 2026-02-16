from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle


class MedicalRAG:

    def __init__(self, knowledge_base_path):

        print("Loading embedding model...")
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')

        print("Loading knowledge base...")
        with open(knowledge_base_path, 'rb') as f:
            self.knowledge_chunks = pickle.load(f)

        print("Building FAISS index...")
        self.index = self._build_index()

        print("RAG pipeline ready")

    def _build_index(self):

        embeddings = self.encoder.encode(self.knowledge_chunks)
        embeddings = np.array(embeddings).astype('float32')

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)

        return index

    def retrieve_context(self, query, top_k=3):

        query_vector = self.encoder.encode([query]).astype('float32')

        distances, indices = self.index.search(query_vector, top_k)

        results = []

        for dist, idx in zip(distances[0], indices[0]):
            results.append({
                "text": self.knowledge_chunks[idx],
                "relevance_score": float(1 / (1 + dist))
            })

        return results
