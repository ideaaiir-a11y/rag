#!/usr/bin/env python3
"""
اسکریپت راه‌انداز سیستم RAG
یک CLI ساده برای مدیریت سیستم
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rag_system import RAGSystem
import argparse


def check_ollama():
    """بررسی نصب و اجرای Ollama"""
    import subprocess

    try:
        result = subprocess.run(
            ['ollama', 'list'],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except:
        return False


def main():
    parser = argparse.ArgumentParser(
        description='🤖 سیستم RAG با Ollama',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
مثال‌های استفاده:

  # مقداردهی از پوشه
  python run.py init --path ./documents

  # پرسش
  python run.py query "سوال شما؟"

  # اجرای رابط وب
  python run.py web

  # چت تعاملی
  python run.py chat
        """
    )

    parser.add_argument(
        'command',
        choices=['init', 'query', 'chat', 'web', 'check'],
        help='دستور اجرایی'
    )

    parser.add_argument(
        'args',
        nargs='*',
        help='آرگومان‌های دستور'
    )

    parser.add_argument(
        '--path',
        help='مسیر پوشه اسناد'
    )

    parser.add_argument(
        '--model',
        default='llama3.2',
        help='نام مدل Ollama'
    )

    parser.add_argument(
        '--k',
        type=int,
        default=3,
        help='تعداد اسناد بازیابی'
    )

    args = parser.parse_args()

    # بررسی Ollama
    if args.command != 'check':
        if not check_ollama():
            print("❌ Ollama در حال اجرا نیست!")
            print("💡 لطفاً Ollama را راه‌اندازی کنید:")
            print("   ollama serve")
            sys.exit(1)

    # اجرای دستورات
    if args.command == 'check':
        check_system()

    elif args.command == 'init':
        if not args.path:
            print("❌ لطفاً مسیر پوشه را مشخص کنید: --path ./documents")
            sys.exit(1)

        init_system(args.path, args.model)

    elif args.command == 'query':
        if not args.args:
            print("❌ لطفاً سوال را وارد کنید")
            sys.exit(1)

        question = ' '.join(args.args)
        query_system(question, args.model, args.k)

    elif args.command == 'chat':
        chat_mode(args.model, args.k)

    elif args.command == 'web':
        run_web_ui()


def check_system():
    """بررسی وضعیت سیستم"""
    import subprocess

    print("=" * 60)
    print("🔍 بررسی وضعیت سیستم")
    print("=" * 60 + "\n")

    # بررسی Ollama
    print("1. Ollama:")
    if check_ollama():
        print("   ✅ در حال اجرا")

        # نمایش مدل‌ها
        try:
            result = subprocess.run(
                ['ollama', 'list'],
                capture_output=True,
                text=True
            )
            print("\n   مدل‌های نصب شده:")
            for line in result.stdout.split('\n')[1:]:
                if line.strip():
                    print(f"   - {line.split()[0]}")
        except:
            pass
    else:
        print("   ❌ در حال اجرا نیست")

    # بررسی Python packages
    print("\n2. Python Packages:")
    packages = [
        'langchain',
        'chromadb',
        'ollama',
        'streamlit'
    ]

    for pkg in packages:
        try:
            __import__(pkg)
            print(f"   ✅ {pkg}")
        except ImportError:
            print(f"   ❌ {pkg} (نصب نشده)")

    # بررسی Vector Store
    print("\n3. Vector Store:")
    if os.path.exists('./data/chroma_db'):
        print("   ✅ موجود است")
    else:
        print("   ⚠️ ایجاد نشده")

    print("\n" + "=" * 60)


def init_system(path, model):
    """مقداردهی سیستم از پوشه"""
    print(f"🚀 مقداردهی سیستم از: {path}")
    print(f"📦 مدل: {model}\n")

    rag = RAGSystem(model_name=model)

    try:
        rag.initialize_from_documents(path)
        print("\n✅ سیستم با موفقیت مقداردهی شد!")
    except Exception as e:
        print(f"\n❌ خطا: {e}")
        sys.exit(1)


def query_system(question, model, k):
    """پرسش از سیستم"""
    print(f"❓ سوال: {question}\n")

    rag = RAGSystem(model_name=model)

    try:
        rag.load_existing_vectorstore()
    except:
        print("❌ Vector Store موجود نیست!")
        print("💡 ابتدا سیستم را مقداردهی کنید:")
        print("   python run.py init --path ./documents")
        sys.exit(1)

    print("🤔 در حال پردازش...\n")

    try:
        answer = rag.chat(question, k=k)
        print(f"💬 پاسخ:\n{answer}\n")
    except Exception as e:
        print(f"❌ خطا: {e}")
        sys.exit(1)


def chat_mode(model, k):
    """حالت چت تعاملی"""
    print("=" * 60)
    print("💬 حالت چت تعاملی")
    print("=" * 60)
    print("\nدستورات:")
    print("  - 'exit' برای خروج")
    print("  - 'clear' برای پاک کردن صفحه")
    print("=" * 60 + "\n")

    rag = RAGSystem(model_name=model)

    try:
        rag.load_existing_vectorstore()
        print("✅ سیستم آماده است!\n")
    except:
        print("❌ Vector Store موجود نیست!")
        sys.exit(1)

    while True:
        try:
            question = input("❓ سوال: ").strip()

            if not question:
                continue

            if question.lower() in ['exit', 'quit', 'خروج']:
                print("\n👋 خداحافظ!")
                break

            if question.lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue

            print("\n🤔 در حال پردازش...\n")
            answer = rag.chat(question, k=k)
            print(f"💬 پاسخ:\n{answer}\n")
            print("-" * 60 + "\n")

        except KeyboardInterrupt:
            print("\n\n👋 خداحافظ!")
            break
        except Exception as e:
            print(f"\n❌ خطا: {e}\n")


def run_web_ui():
    """اجرای رابط وب"""
    import subprocess

    print("🌐 راه‌اندازی رابط وب...")
    print("📍 آدرس: http://localhost:8501\n")

    try:
        subprocess.run(['streamlit', 'run', 'app.py'])
    except KeyboardInterrupt:
        print("\n\n✅ رابط وب بسته شد")
    except Exception as e:
        print(f"❌ خطا: {e}")


if __name__ == "__main__":
    main()
