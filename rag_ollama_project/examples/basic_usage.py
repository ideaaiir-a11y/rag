"""
مثال استفاده پایه از سیستم RAG
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from rag_system import RAGSystem


def basic_example():
    """مثال ساده استفاده از RAG"""

    print("=" * 60)
    print("🚀 مثال استفاده پایه از سیستم RAG")
    print("=" * 60 + "\n")

    # 1. ایجاد سیستم RAG
    print("1️⃣ ایجاد سیستم RAG...")
    rag = RAGSystem(
        model_name="llama3.2",
        embedding_model="nomic-embed-text",
        chunk_size=500
    )

    # 2. بارگذاری اسناد
    print("\n2️⃣ بارگذاری اسناد...")
    documents_path = os.path.join(os.path.dirname(__file__), '..', 'documents')

    try:
        rag.initialize_from_documents(documents_path)
    except Exception as e:
        print(f"❌ خطا: {e}")
        print("💡 لطفاً اسناد خود را در پوشه 'documents' قرار دهید")
        return

    # 3. پرسش‌های نمونه
    print("\n3️⃣ پرسش از سیستم...\n")

    questions = [
        "خلاصه‌ای از اسناد بده",
        "موضوع اصلی چیست؟",
        "نکات کلیدی کدامند؟"
    ]

    for i, question in enumerate(questions, 1):
        print(f"\n{'─' * 60}")
        print(f"سوال {i}: {question}")
        print('─' * 60)

        answer = rag.chat(question, k=3)
        print(f"\n💬 پاسخ:\n{answer}\n")

    print("\n" + "=" * 60)
    print("✅ اتمام مثال پایه")
    print("=" * 60)


def query_with_sources():
    """مثال دریافت پاسخ با منابع"""

    print("\n\n" + "=" * 60)
    print("📚 مثال دریافت پاسخ با منابع")
    print("=" * 60 + "\n")

    rag = RAGSystem(model_name="llama3.2")

    # بارگذاری Vector Store موجود
    try:
        rag.load_existing_vectorstore()
    except:
        print("❌ Vector Store موجود نیست. ابتدا مثال اول را اجرا کنید.")
        return

    # پرسش با منابع
    question = "مهمترین اطلاعات چیست؟"
    print(f"❓ سوال: {question}\n")

    result = rag.query(
        question=question,
        k=3,
        return_sources=True
    )

    print(f"💬 پاسخ:\n{result['answer']}\n")

    if result['sources']:
        print(f"\n📖 منابع ({len(result['sources'])} سند):")
        for i, doc in enumerate(result['sources'], 1):
            print(f"\n{i}. {doc.page_content[:150]}...")

    print("\n" + "=" * 60)
    print("✅ اتمام مثال منابع")
    print("=" * 60)


if __name__ == "__main__":
    # اجرای مثال‌ها
    basic_example()

    input("\n⏸️  Enter برای ادامه فشار دهید...")

    query_with_sources()
