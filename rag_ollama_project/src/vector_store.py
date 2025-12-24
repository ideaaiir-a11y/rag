"""
ماژول Vector Store (ذخیره‌سازی برداری)
مسئول ذخیره و جستجوی Embeddings با استفاده از ChromaDB
"""

from typing import List, Optional
import chromadb
from chromadb.config import Settings
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma


class VectorStore:
    """کلاس مدیریت Vector Database"""

    def __init__(
        self,
        collection_name: str = "rag_documents",
        persist_directory: str = "./data/chroma_db",
        embedding_model: str = "nomic-embed-text"
    ):
        """
        مقداردهی اولیه Vector Store

        Args:
            collection_name: نام مجموعه در دیتابیس
            persist_directory: مسیر ذخیره دائمی
            embedding_model: مدل Embedding از Ollama
        """
        self.collection_name = collection_name
        self.persist_directory = persist_directory
        self.embedding_model_name = embedding_model

        # ایجاد مدل Embedding
        self.embeddings = OllamaEmbeddings(
            model=embedding_model,
            base_url="http://localhost:11434"
        )

        # مقداردهی Vector Store
        self.vectorstore = None

    def create_vectorstore(self, documents: List) -> None:
        """
        ایجاد Vector Store جدید از اسناد

        Args:
            documents: لیست قطعات متنی
        """
        try:
            self.vectorstore = Chroma.from_documents(
                documents=documents,
                embedding=self.embeddings,
                collection_name=self.collection_name,
                persist_directory=self.persist_directory
            )

            print(f"✅ Vector Store ایجاد شد: {len(documents)} سند")

        except Exception as e:
            raise Exception(f"خطا در ایجاد Vector Store: {str(e)}")

    def load_vectorstore(self) -> None:
        """بارگذاری Vector Store موجود"""
        try:
            self.vectorstore = Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embeddings,
                persist_directory=self.persist_directory
            )

            print("✅ Vector Store بارگذاری شد")

        except Exception as e:
            raise Exception(f"خطا در بارگذاری Vector Store: {str(e)}")

    def add_documents(self, documents: List) -> None:
        """
        افزودن اسناد جدید به Vector Store موجود

        Args:
            documents: لیست قطعات متنی جدید
        """
        if self.vectorstore is None:
            raise ValueError("Vector Store ایجاد نشده است")

        try:
            self.vectorstore.add_documents(documents)
            print(f"✅ {len(documents)} سند جدید اضافه شد")

        except Exception as e:
            raise Exception(f"خطا در افزودن اسناد: {str(e)}")

    def similarity_search(
        self,
        query: str,
        k: int = 3
    ) -> List:
        """
        جستجوی مشابهت برای یافتن اسناد مرتبط

        Args:
            query: متن سوال
            k: تعداد نتایج برگشتی

        Returns:
            لیست اسناد مرتبط
        """
        if self.vectorstore is None:
            raise ValueError("Vector Store ایجاد نشده است")

        try:
            results = self.vectorstore.similarity_search(query, k=k)
            return results

        except Exception as e:
            raise Exception(f"خطا در جستجو: {str(e)}")

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 3
    ) -> List:
        """
        جستجوی مشابهت به همراه امتیاز

        Args:
            query: متن سوال
            k: تعداد نتایج

        Returns:
            لیست (سند، امتیاز)
        """
        if self.vectorstore is None:
            raise ValueError("Vector Store ایجاد نشده است")

        try:
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            return results

        except Exception as e:
            raise Exception(f"خطا در جستجو: {str(e)}")

    def delete_collection(self) -> None:
        """حذف کامل مجموعه"""
        try:
            if self.vectorstore is not None:
                self.vectorstore.delete_collection()
                self.vectorstore = None
                print("✅ مجموعه حذف شد")

        except Exception as e:
            raise Exception(f"خطا در حذف مجموعه: {str(e)}")

    def get_retriever(self, k: int = 3):
        """
        دریافت Retriever برای استفاده در زنجیره RAG

        Args:
            k: تعداد اسناد بازیابی شده

        Returns:
            Retriever object
        """
        if self.vectorstore is None:
            raise ValueError("Vector Store ایجاد نشده است")

        return self.vectorstore.as_retriever(
            search_kwargs={"k": k}
        )


if __name__ == "__main__":
    # تست ماژول
    print("ماژول Vector Store آماده است ✅")
