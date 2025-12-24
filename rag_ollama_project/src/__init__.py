"""
فایل __init__.py برای پکیج src
"""

from .document_processor import DocumentProcessor
from .vector_store import VectorStore
from .ollama_llm import OllamaLLM, RAGPromptTemplate
from .rag_system import RAGSystem

__all__ = [
    'DocumentProcessor',
    'VectorStore',
    'OllamaLLM',
    'RAGPromptTemplate',
    'RAGSystem'
]

__version__ = '1.0.0'
__author__ = 'Fellou AI Agent'
