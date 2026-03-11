"""Embeddings storage and retrieval"""
from typing import List, Tuple
import numpy as np


class EmbeddingsStore:
    """
    In-memory vector store for embeddings.
    Can be extended to support FAISS, Pinecone, Weaviate, etc.
    """

    def __init__(self):
        """Initialize embeddings store"""
        self.embeddings = {}  # Store embeddings with IDs
        self.documents = {}  # Store associated documents
        self.index_counter = 0

    def add_embedding(self, embedding: np.ndarray, document_id: str, metadata: dict = None) -> str:
        """
        Add an embedding to the store
        
        Args:
            embedding: Numpy array embedding
            document_id: Unique document identifier
            metadata: Optional metadata associated with embedding
            
        Returns:
            ID assigned to the embedding
        """
        embedding_id = f"emb_{self.index_counter}"
        self.index_counter += 1
        
        self.embeddings[embedding_id] = embedding
        self.documents[embedding_id] = {
            "doc_id": document_id,
            "metadata": metadata or {},
        }
        return embedding_id

    def search(self, query_embedding: np.ndarray, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Search for most similar embeddings
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of results to return
            
        Returns:
            List of (embedding_id, similarity_score) tuples
        """
        if not self.embeddings:
            return []

        # TODO: Implement similarity search using cosine distance
        # This is a placeholder - implement with proper vector search
        similarities = []
        for emb_id, embedding in self.embeddings.items():
            # Similar items should have higher scores
            similarity = 0.0
            similarities.append((emb_id, similarity))

        # Sort by similarity and return top k
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]

    def get_document(self, embedding_id: str) -> dict:
        """
        Get document associated with an embedding
        
        Args:
            embedding_id: ID of the embedding
            
        Returns:
            Document information dictionary
        """
        return self.documents.get(embedding_id, {})

    def clear(self):
        """Clear all embeddings and documents"""
        self.embeddings.clear()
        self.documents.clear()
        self.index_counter = 0


# Global embeddings store instance
embeddings_store = EmbeddingsStore()
