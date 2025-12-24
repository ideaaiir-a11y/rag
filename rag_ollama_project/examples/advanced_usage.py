"""
مثال‌های پیشرفته استفاده از RAG
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from rag_system import RAGSystem
import json


def advanced_configuration():
    """مثال پیکربندی پیشرفته"""

    print("=" * 60)
    print("⚙️ پیکربندی پیشرفته سیستم RAG")
    print("=" * 60 + "\n")

    # بارگذاری config
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.json')

    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    # ایجاد سیستم با تنظیمات سفارشی
    rag = RAGSystem(
        model_name=config['llm']['model_name'],
        embedding_model=config['embedding']['model_name'],
        persist_directory=config['vectorstore']['persist_directory'],
        chunk_size=config['document_processing']['chunk_size'],
        chunk_overlap=config['document_processing']['chunk_overlap'],
        temperature=config['llm']['temperature']
    )

    print("✅ سیستم با تنظیمات سفارشی ایجاد شد")
    print(f"   - مدل LLM: {config['llm']['model_name']}")
    print(f"   - مدل Embedding: {config['embedding']['model_name']}")
    print(f"   - Chunk Size: {config['document_processing']['chunk_size']}")

    return rag


def get_sources_with_scores():
    """مثال دریافت منابع با امتیاز مشابهت"""

    print("\n\n" + "=" * 60)
    print("🎯 دریافت منابع با امتیاز مشابهت")
    print("=" * 60 + "\n")

    rag = RAGSystem()

    try:
        rag.load_existing_vectorstore()
    except:
        print("❌ Vector Store موجود نیست")
        return

    question = "موضوع اصلی اسناد چیست؟"
    print(f"❓ سوال: {question}\n")

    sources = rag.get_sources_with_scores(question, k=5)

    print(f"📊 یافت شد {len(sources)} سند مرتبط:\n")

    for i, (doc, score) in enumerate(sources, 1):
        print(f"{i}. امتیاز مشابهت: {score:.4f}")
        print(f"   محتوا: {doc.page_content[:100]}...")
        print()


def add_new_documents():
    """مثال افزودن اسناد جدید"""

    print("\n\n" + "=" * 60)
    print("➕ افزودن اسناد جدید")
    print("=" * 60 + "\n")

    rag = RAGSystem()

    try:
        rag.load_existing_vectorstore()
        print("✅ Vector Store موجود بارگذاری شد")
    except:
        print("❌ Vector Store موجود نیست. ابتدا سیستم را مقداردهی کنید.")
        return

    # فرض کنید فایل جدیدی دارید
    new_doc_path = input("\n📄 مسیر سند جدید (یا Enter برای رد شدن): ")

    if new_doc_path and os.path.exists(new_doc_path):
        try:
            rag.add_documents(new_doc_path)
            print("✅ سند جدید با موفقیت اضافه شد")
        except Exception as e:
            print(f"❌ خطا: {e}")
    else:
        print("⏭️  رد شد")


def interactive_chat():
    """چت تعاملی با سیستم RAG"""

    print("\n\n" + "=" * 60)
    print("💬 چت تعاملی با سیستم RAG")
    print("=" * 60)
    print("\nدستورات:")
    print("  - 'exit' یا 'quit' برای خروج")
    print("  - 'sources' برای نمایش منابع")
    print("=" * 60 + "\n")

    rag = RAGSystem()

    try:
        rag.load_existing_vectorstore()
        print("✅ سیستم آماده است!\n")
    except:
        print("❌ Vector Store موجود نیست")
        return

    while True:
        question = input("\n❓ سوال شما: ").strip()

        if not question:
            continue

        if question.lower() in ['exit', 'quit', 'خروج']:
            print("\n👋 خداحافظ!")
            break

        if question.lower() == 'sources':
            src_query = input("   جستجو برای: ")
            sources = rag.get_sources_with_scores(src_query, k=3)

            print(f"\n📚 {len(sources)} منبع یافت شد:")
            for i, (doc, score) in enumerate(sources, 1):
                print(f"\n{i}. امتیاز: {score:.3f}")
                print(f"   {doc.page_content[:150]}...")
            continue

        try:
            print("\n💭 در حال پردازش...\n")
            answer = rag.chat(question, k=3)
            print(f"💬 پاسخ:\n{answer}")

        except Exception as e:
            print(f"\n❌ خطا: {e}")


def batch_questions():
    """پردازش دسته‌ای سوالات"""

    print("\n\n" + "=" * 60)
    print("📦 پردازش دسته‌ای سوالات")
    print("=" * 60 + "\n")

    rag = RAGSystem()

    try:
        rag.load_existing_vectorstore()
    except:
        print("❌ Vector Store موجود نیست")
        return

    # لیست سوالات
    questions = [
        "خلاصه اسناد چیست؟",
        "نکات کلیدی کدامند؟",
        "موضوعات اصلی چه هستند؟",
        "پیشنهادات و توصیه‌ها چیست؟",
        "نتیجه‌گیری نهایی چیست؟"
    ]

    results = []

    print(f"🔄 پردازش {len(questions)} سوال...\n")

    for i, question in enumerate(questions, 1):
        print(f"[{i}/{len(questions)}] {question}")

        try:
            answer = rag.chat(question, k=3)
            results.append({
                "question": question,
                "answer": answer,
                "status": "success"
            })
            print("   ✅ انجام شد\n")

        except Exception as e:
            results.append({
                "question": question,
                "answer": None,
                "status": "error",
                "error": str(e)
            })
            print(f"   ❌ خطا: {e}\n")

    # نمایش نتایج
    print("\n" + "=" * 60)
    print("📊 نتایج:")
    print("=" * 60 + "\n")

    for i, result in enumerate(results, 1):
        print(f"{i}. {result['question']}")
        if result['status'] == 'success':
            print(f"   ✅ {result['answer'][:100]}...\n")
        else:
            print(f"   ❌ خطا: {result['error']}\n")


if __name__ == "__main__":
    print("\n🎓 مثال‌های پیشرفته RAG\n")
    print("انتخاب کنید:")
    print("1. پیکربندی پیشرفته")
    print("2. دریافت منابع با امتیاز")
    print("3. افزودن اسناد جدید")
    print("4. چت تعاملی")
    print("5. پردازش دسته‌ای")
    print("6. همه موارد")

    choice = input("\nانتخاب (1-6): ").strip()

    if choice == '1':
        advanced_configuration()
    elif choice == '2':
        get_sources_with_scores()
    elif choice == '3':
        add_new_documents()
    elif choice == '4':
        interactive_chat()
    elif choice == '5':
        batch_questions()
    elif choice == '6':
        advanced_configuration()
        get_sources_with_scores()
        add_new_documents()
        batch_questions()
    else:
        print("❌ انتخاب نامعتبر")
