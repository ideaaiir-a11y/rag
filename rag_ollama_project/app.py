"""
رابط وب Streamlit برای سیستم RAG
"""

import streamlit as st
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rag_system import RAGSystem
from document_processor import DocumentProcessor
import json


# تنظیمات صفحه
st.set_page_config(
    page_title="سیستم RAG با Ollama",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# استایل سفارشی
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTextInput > div > div > input {
        font-size: 16px;
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #e3f2fd;
    }
    .bot-message {
        background-color: #f5f5f5;
    }
    </style>
""", unsafe_allow_html=True)


# مقداردهی Session State
if 'rag_system' not in st.session_state:
    st.session_state.rag_system = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'initialized' not in st.session_state:
    st.session_state.initialized = False


def initialize_rag():
    """مقداردهی سیستم RAG"""
    try:
        with st.spinner("🔄 در حال راه‌اندازی سیستم RAG..."):
            rag = RAGSystem(
                model_name=st.session_state.model_name,
                embedding_model=st.session_state.embedding_model,
                temperature=st.session_state.temperature,
                chunk_size=st.session_state.chunk_size
            )
            st.session_state.rag_system = rag
            st.success("✅ سیستم RAG آماده است!")
            return True
    except Exception as e:
        st.error(f"❌ خطا در راه‌اندازی: {e}")
        return False


def main():
    """تابع اصلی رابط کاربری"""

    # هدر
    st.title("🤖 سیستم RAG با Ollama")
    st.markdown("### سیستم پرسش و پاسخ هوشمند بر اساس اسناد شما")
    st.divider()

    # Sidebar - تنظیمات
    with st.sidebar:
        st.header("⚙️ تنظیمات")

        # بارگذاری config
        config_path = "config.json"
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
        else:
            config = {
                "llm": {"model_name": "llama3.2", "temperature": 0.7},
                "embedding": {"model_name": "nomic-embed-text"},
                "document_processing": {"chunk_size": 500}
            }

        st.session_state.model_name = st.selectbox(
            "مدل LLM",
            ["llama3.2", "llama3.2:1b", "qwen3:4b", "mistral"],
            index=0
        )

        st.session_state.embedding_model = st.selectbox(
            "مدل Embedding",
            ["nomic-embed-text", "mxbai-embed-large"],
            index=0
        )

        st.session_state.temperature = st.slider(
            "Temperature (خلاقیت)",
            0.0, 1.0, 0.7, 0.1
        )

        st.session_state.chunk_size = st.number_input(
            "اندازه قطعات متن",
            100, 1000, 500, 50
        )

        st.session_state.top_k = st.slider(
            "تعداد اسناد بازیابی",
            1, 10, 3, 1
        )

        st.divider()

        # دکمه راه‌اندازی
        if st.button("🚀 راه‌اندازی سیستم", type="primary"):
            initialize_rag()

        st.divider()

        # آمار
        if st.session_state.initialized:
            st.metric("وضعیت", "✅ فعال")
            st.metric("تعداد چت‌ها", len(st.session_state.chat_history))
        else:
            st.metric("وضعیت", "⏸️ غیرفعال")

    # محتوای اصلی
    tab1, tab2, tab3 = st.tabs(["💬 چت", "📤 بارگذاری اسناد", "ℹ️ راهنما"])

    # تب 1: چت
    with tab1:
        if not st.session_state.rag_system:
            st.warning("⚠️ لطفاً ابتدا سیستم را از منوی کناری راه‌اندازی کنید")
        else:
            # نمایش تاریخچه چت
            for message in st.session_state.chat_history:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div class="chat-message user-message">
                        <b>🙋 شما:</b><br>
                        {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="chat-message bot-message">
                        <b>🤖 دستیار:</b><br>
                        {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)

                    # نمایش منابع
                    if "sources" in message and message["sources"]:
                        with st.expander("📚 مشاهده منابع"):
                            for i, source in enumerate(message["sources"], 1):
                                st.text_area(
                                    f"منبع {i}",
                                    source.page_content[:300] + "...",
                                    height=100
                                )

            # فرم پرسش
            with st.form(key="question_form", clear_on_submit=True):
                question = st.text_input(
                    "سوال خود را بپرسید:",
                    placeholder="مثلاً: خلاصه این اسناد چیست؟"
                )

                col1, col2 = st.columns([1, 5])
                with col1:
                    submit = st.form_submit_button("ارسال", type="primary")
                with col2:
                    show_sources = st.checkbox("نمایش منابع", value=True)

                if submit and question:
                    if not st.session_state.initialized:
                        st.error("❌ اسناد بارگذاری نشده! به تب 'بارگذاری اسناد' بروید")
                    else:
                        # افزودن سوال به تاریخچه
                        st.session_state.chat_history.append({
                            "role": "user",
                            "content": question
                        })

                        # دریافت پاسخ
                        with st.spinner("🤔 در حال فکر کردن..."):
                            try:
                                result = st.session_state.rag_system.query(
                                    question=question,
                                    k=st.session_state.top_k,
                                    return_sources=show_sources
                                )

                                # افزودن پاسخ به تاریخچه
                                st.session_state.chat_history.append({
                                    "role": "assistant",
                                    "content": result["answer"],
                                    "sources": result.get("sources", [])
                                })

                                st.rerun()

                            except Exception as e:
                                st.error(f"❌ خطا: {e}")

            # دکمه پاک کردن تاریخچه
            if st.button("🗑️ پاک کردن تاریخچه"):
                st.session_state.chat_history = []
                st.rerun()

    # تب 2: بارگذاری اسناد
    with tab2:
        st.header("📤 بارگذاری اسناد")

        if not st.session_state.rag_system:
            st.warning("⚠️ لطفاً ابتدا سیستم را راه‌اندازی کنید")
        else:
            upload_method = st.radio(
                "روش بارگذاری:",
                ["آپلود فایل", "انتخاب پوشه"]
            )

            if upload_method == "آپلود فایل":
                uploaded_files = st.file_uploader(
                    "فایل‌های خود را انتخاب کنید",
                    type=['txt', 'pdf', 'docx'],
                    accept_multiple_files=True
                )

                if uploaded_files:
                    if st.button("شروع پردازش", type="primary"):
                        process_uploaded_files(uploaded_files)

            else:
                folder_path = st.text_input(
                    "مسیر پوشه:",
                    placeholder="مثلاً: ./documents"
                )

                if folder_path and st.button("بارگذاری از پوشه", type="primary"):
                    process_folder(folder_path)

    # تب 3: راهنما
    with tab3:
        st.header("ℹ️ راهنمای استفاده")

        st.markdown("""
        ### 🚀 شروع سریع

        1. **راه‌اندازی سیستم:**
           - از منوی کناری تنظیمات را انجام دهید
           - دکمه "راه‌اندازی سیستم" را بزنید

        2. **بارگذاری اسناد:**
           - به تب "بارگذاری اسناد" بروید
           - فایل‌های خود را آپلود کنید

        3. **پرسش:**
           - به تب "چت" بروید
           - سوال خود را بپرسید

        ---

        ### 📝 فرمت‌های پشتیبانی شده
        - 📄 TXT
        - 📕 PDF
        - 📘 DOCX

        ---

        ### ⚙️ تنظیمات

        - **Temperature**: میزان خلاقیت پاسخ‌ها (0 = دقیق، 1 = خلاق)
        - **Chunk Size**: اندازه قطعات متن (کوچکتر = دقیق‌تر)
        - **Top K**: تعداد اسناد مرتبط برای هر پاسخ

        ---

        ### 💡 نکات
        - برای پاسخ‌های دقیق‌تر، Temperature را پایین بیاورید
        - برای اسناد بلند، Chunk Size کوچکتر بهتر است
        - نمایش منابع به شما کمک می‌کند صحت پاسخ را بررسی کنید
        """)


def process_uploaded_files(files):
    """پردازش فایل‌های آپلود شده"""

    # ذخیره موقت فایل‌ها
    temp_dir = "temp_uploads"
    os.makedirs(temp_dir, exist_ok=True)

    saved_files = []

    for file in files:
        file_path = os.path.join(temp_dir, file.name)
        with open(file_path, 'wb') as f:
            f.write(file.getbuffer())
        saved_files.append(file_path)

    # پردازش
    with st.spinner("🔄 در حال پردازش اسناد..."):
        try:
            if not st.session_state.initialized:
                st.session_state.rag_system.initialize_from_documents(temp_dir)
                st.session_state.initialized = True
            else:
                st.session_state.rag_system.add_documents(temp_dir)

            st.success(f"✅ {len(files)} فایل با موفقیت پردازش شد!")

        except Exception as e:
            st.error(f"❌ خطا: {e}")

    # پاک کردن فایل‌های موقت
    for file_path in saved_files:
        try:
            os.remove(file_path)
        except:
            pass


def process_folder(folder_path):
    """پردازش پوشه"""

    if not os.path.exists(folder_path):
        st.error("❌ پوشه پیدا نشد!")
        return

    with st.spinner("🔄 در حال پردازش..."):
        try:
            if not st.session_state.initialized:
                st.session_state.rag_system.initialize_from_documents(folder_path)
                st.session_state.initialized = True
            else:
                st.session_state.rag_system.add_documents(folder_path)

            st.success("✅ اسناد پوشه پردازش شد!")

        except Exception as e:
            st.error(f"❌ خطا: {e}")


if __name__ == "__main__":
    main()
