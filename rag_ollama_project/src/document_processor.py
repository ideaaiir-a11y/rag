"""
ماژول پردازش اسناد (Document Processor)
این ماژول مسئول بارگذاری و پردازش اسناد مختلف است
"""

import os
from typing import List, Optional
from langchain_community.document_loaders import (
    TextLoader,
    PDFMinerLoader,
    Docx2txtLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentProcessor:
    """کلاس پردازش و بارگذاری اسناد"""

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        مقداردهی اولیه

        Args:
            chunk_size: اندازه هر قطعه متن
            chunk_overlap: تداخل بین قطعات
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ".", "!", "?", "،", "؛", " ", ""]
        )

    def load_document(self, file_path: str) -> List:
        """
        بارگذاری سند از فایل

        Args:
            file_path: مسیر فایل

        Returns:
            لیست اسناد بارگذاری شده
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"فایل پیدا نشد: {file_path}")

        file_extension = os.path.splitext(file_path)[1].lower()

        try:
            if file_extension == '.txt':
                loader = TextLoader(file_path, encoding='utf-8')
            elif file_extension == '.pdf':
                loader = PDFMinerLoader(file_path)
            elif file_extension in ['.docx', '.doc']:
                loader = Docx2txtLoader(file_path)
            else:
                raise ValueError(f"فرمت فایل پشتیبانی نمی‌شود: {file_extension}")

            documents = loader.load()
            return documents

        except Exception as e:
            raise Exception(f"خطا در بارگذاری فایل: {str(e)}")

    def load_directory(self, directory_path: str) -> List:
        """
        بارگذاری تمام اسناد از یک پوشه

        Args:
            directory_path: مسیر پوشه

        Returns:
            لیست تمام اسناد بارگذاری شده
        """
        if not os.path.exists(directory_path):
            raise FileNotFoundError(f"پوشه پیدا نشد: {directory_path}")

        all_documents = []
        supported_extensions = ['.txt', '.pdf', '.docx', '.doc']

        for filename in os.listdir(directory_path):
            file_path = os.path.join(directory_path, filename)

            if os.path.isfile(file_path):
                file_extension = os.path.splitext(filename)[1].lower()

                if file_extension in supported_extensions:
                    try:
                        documents = self.load_document(file_path)
                        all_documents.extend(documents)
                        print(f"✅ بارگذاری شد: {filename}")
                    except Exception as e:
                        print(f"❌ خطا در بارگذاری {filename}: {str(e)}")

        return all_documents

    def split_documents(self, documents: List) -> List:
        """
        تقسیم اسناد به قطعات کوچک‌تر

        Args:
            documents: لیست اسناد

        Returns:
            لیست قطعات متنی
        """
        chunks = self.text_splitter.split_documents(documents)
        return chunks

    def process_documents(self, source_path: str) -> List:
        """
        پردازش کامل اسناد (بارگذاری + تقسیم)

        Args:
            source_path: مسیر فایل یا پوشه

        Returns:
            لیست قطعات متنی آماده
        """
        # بارگذاری اسناد
        if os.path.isfile(source_path):
            documents = self.load_document(source_path)
        elif os.path.isdir(source_path):
            documents = self.load_directory(source_path)
        else:
            raise ValueError(f"مسیر نامعتبر: {source_path}")

        # تقسیم به قطعات
        chunks = self.split_documents(documents)

        print(f"\n📊 آمار پردازش:")
        print(f"   تعداد اسناد: {len(documents)}")
        print(f"   تعداد قطعات: {len(chunks)}")

        return chunks


if __name__ == "__main__":
    # تست ماژول
    processor = DocumentProcessor(chunk_size=500, chunk_overlap=50)

    # مثال استفاده
    print("ماژول Document Processor آماده است ✅")
