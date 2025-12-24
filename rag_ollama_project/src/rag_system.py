"""
سیستم کامل RAG (Retrieval-Augmented Generation)
ترکیب تمام ماژول‌ها برای ایجاد یک سیستم RAG کارآمد
"""

import os
from typing import List, Optional, Dict
from document_processor import DocumentProcessor
from vector_store import VectorStore
from ollama_llm import OllamaLLM, RAGPromptTemplate


class RAGSystem:
    """سیستم کامل RAG با Ollama"""

    def __init__(
        self,
        model_name: str = "llama3.2",
        embedding_model: str = "nomic-embed-text",
        persist_directory: str = "./data/chroma_db",
        chunk_size: int = 500,
        chunk_overlap: int = 50,
        temperature: float = 0.7
    ):
        """
        مقداردهی سیستم RAG

        Args:
            model_name: نام مدل LLM
            embedding_model: نام مدل Embedding
            persist_directory: مسیر ذخیره Vector Store
            chunk_size: اندازه قطعات متن
            chunk_overlap: تداخل قطعات
            temperature: پارامتر خلاقیت مدل
        """
        print("🚀 راه‌اندازی سیستم RAG...")

        # ایجاد ماژول‌ها
        self.document_processor = DocumentProcessor(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        self.vector_store = VectorStore(
            collection_name="rag_documents",
            persist_directory=persist_directory,
            embedding_model=embedding_model
        )

        self.llm = OllamaLLM(
            model_name=model_name,
            temperature=temperature
        )

        self.is_initialized = False

        print("✅ سیستم RAG آماده است!\n")

    def initialize_from_documents(self, source_path: str) -> None:
        """
        مقداردهی اولیه از اسناد

        Args:
            source_path: مسیر فایل یا پوشه اسناد
        """
        print(f"📂 بارگذاری اسناد از: {source_path}")

        # پردازش اسناد
        chunks = self.document_processor.process_documents(source_path)

        if not chunks:
            raise ValueError("هیچ سندی پردازش نشد!")

        # ایجاد Vector Store
        print("\n🔄 ایجاد Vector Store...")
        self.vector_store.create_vectorstore(chunks)

        self.is_initialized = True
        print("\n✅ سیستم با موفقیت مقداردهی شد!")

    def load_existing_vectorstore(self) -> None:
        """بارگذاری Vector Store موجود"""
        print("📂 بارگذاری Vector Store موجود...")
        self.vector_store.load_vectorstore()
        self.is_initialized = True
        print("✅ Vector Store بارگذاری شد!")

    def add_documents(self, source_path: str) -> None:
        """
        افزودن اسناد جدید

        Args:
            source_path: مسیر فایل یا پوشه
        """
        if not self.is_initialized:
            raise ValueError("سیستم مقداردهی نشده است!")

        print(f"➕ افزودن اسناد جدید از: {source_path}")

        chunks = self.document_processor.process_documents(source_path)
        self.vector_store.add_documents(chunks)

        print("✅ اسناد جدید اضافه شد!")

    def query(
        self,
        question: str,
        k: int = 3,
        return_sources: bool = False
    ) -> Dict:
        """
        پرسش از سیستم RAG

        Args:
            question: سوال کاربر
            k: تعداد اسناد بازیابی شده
            return_sources: بازگشت منابع

        Returns:
            دیکشنری شامل پاسخ و منابع
        """
        if not self.is_initialized:
            raise ValueError("سیستم مقداردهی نشده است!")

        # جستجو در Vector Store
        relevant_docs = self.vector_store.similarity_search(question, k=k)

        if not relevant_docs:
            return {
                "answer": "متاسفانه اطلاعات مرتبطی در اسناد موجود پیدا نشد.",
                "sources": []
            }

        # ایجاد Context
        context = "\n\n".join([doc.page_content for doc in relevant_docs])

        # تولید پاسخ
        prompt = RAGPromptTemplate.get_qa_prompt().format(
            context=context,
            question=question
        )

        answer = self.llm.generate(prompt)

        result = {
            "answer": answer,
            "sources": relevant_docs if return_sources else []
        }

        return result

    def chat(self, question: str, k: int = 3) -> str:
        """
        رابط ساده گفتگو

        Args:
            question: سوال کاربر
            k: تعداد اسناد مرتبط

        Returns:
            پاسخ به صورت رشته
        """
        result = self.query(question, k=k, return_sources=False)
        return result["answer"]

    def get_sources_with_scores(self, question: str, k: int = 3) -> List:
        """
        دریافت منابع همراه با امتیاز مشابهت

        Args:
            question: سوال
            k: تعداد نتایج

        Returns:
            لیست (سند، امتیاز)
        """
        if not self.is_initialized:
            raise ValueError("سیستم مقداردهی نشده است!")

        return self.vector_store.similarity_search_with_score(question, k=k)


def main():
    """تابع اصلی برای تست"""

    # ایجاد سیستم RAG
    rag = RAGSystem(
        model_name="llama3.2",
        embedding_model="nomic-embed-text"
    )

    # مثال استفاده
    print("\n" + "="*50)
    print("سیستم RAG با Ollama آماده است!")
    print("="*50 + "\n")

    # راهنمای استفاده
    print("📖 راهنمای استفاده:")
    print("1. rag.initialize_from_documents('path/to/docs')")
    print("2. answer = rag.chat('سوال شما')")
    print("3. result = rag.query('سوال', return_sources=True)")


if __name__ == "__main__":
    main()
