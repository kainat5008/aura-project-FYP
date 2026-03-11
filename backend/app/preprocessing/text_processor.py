"""Text preprocessing utilities"""
from typing import List
import re


class TextProcessor:
    """Utility class for text preprocessing"""

    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Raw text input
            
        Returns:
            Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Remove special characters (keep alphanumeric, spaces, and punctuation)
        text = re.sub(r'[^\w\s.!?,-]', '', text)
        return text

    @staticmethod
    def tokenize(text: str) -> List[str]:
        """
        Tokenize text into words
        
        Args:
            text: Text to tokenize
            
        Returns:
            List of tokens
        """
        # TODO: Implement proper tokenization (use NLTK or spaCy)
        return text.split()

    @staticmethod
    def remove_stopwords(tokens: List[str]) -> List[str]:
        """
        Remove common stopwords from tokens
        
        Args:
            tokens: List of tokens
            
        Returns:
            Filtered tokens without stopwords
        """
        # TODO: Implement stopword removal
        return tokens

    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """
        Split text into overlapping chunks
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        chunks = []
        step = chunk_size - overlap
        for i in range(0, len(text), step):
            chunks.append(text[i : i + chunk_size])
        return chunks

    @staticmethod
    def preprocess_for_embedding(text: str) -> str:
        """
        Preprocess text specifically for embedding generation
        
        Args:
            text: Raw text
            
        Returns:
            Processed text ready for embedding
        """
        text = TextProcessor.clean_text(text)
        tokens = TextProcessor.tokenize(text)
        tokens = TextProcessor.remove_stopwords(tokens)
        return " ".join(tokens)


# Global text processor instance
text_processor = TextProcessor()
