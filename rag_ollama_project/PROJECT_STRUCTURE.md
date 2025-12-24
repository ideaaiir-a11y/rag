# 📁 ساختار پروژه RAG با Ollama

```
rag_ollama_project/
│
├── 📂 src/                          # کدهای اصلی پروژه
│   ├── __init__.py                  # فایل init برای پکیج
│   ├── document_processor.py        # پردازش و بارگذاری اسناد
│   ├── vector_store.py              # مدیریت Vector Database
│   ├── ollama_llm.py                # اتصال به Ollama
│   └── rag_system.py                # سیستم کامل RAG
│
├── 📂 examples/                     # مثال‌های کاربردی
│   ├── basic_usage.py              # استفاده پایه
│   └── advanced_usage.py           # استفاده پیشرفته
│
├── 📂 documents/                    # پوشه اسناد نمونه
│   └── sample.txt                  # سند نمونه برای تست
│
├── 📂 data/                         # ذخیره‌سازی داده‌ها
│   ├── chroma_db/                  # Vector Database (خودکار)
│   └── README.md                   # توضیحات پوشه
│
├── 📄 app.py                        # رابط وب Streamlit
├── 📄 run.py                        # اسکریپت CLI
├── 📄 config.json                   # فایل پیکربندی
├── 📄 requirements.txt              # وابستگی‌های Python
│
├── 📄 README.md                     # مستندات کامل
├── 📄 QUICKSTART.md                 # راهنمای شروع سریع
├── 📄 CHANGELOG.md                  # تاریخچه تغییرات
├── 📄 LICENSE                       # لایسنس MIT
└── 📄 .gitignore                    # Git ignore rules

```

## 📦 توضیح فایل‌ها

### کدهای اصلی (src/)

| فایل | توضیحات | خطوط کد |
|------|---------|---------|
| `document_processor.py` | بارگذاری و تقسیم اسناد | ~150 |
| `vector_store.py` | ChromaDB و Embeddings | ~180 |
| `ollama_llm.py` | مدیریت مدل Ollama | ~120 |
| `rag_system.py` | سیستم یکپارچه RAG | ~200 |

### مثال‌ها (examples/)

| فایل | سطح | موضوع |
|------|-----|-------|
| `basic_usage.py` | مبتدی | استفاده پایه |
| `advanced_usage.py` | پیشرفته | ویژگی‌های پیشرفته |

### رابط‌های کاربری

| فایل | نوع | توضیحات |
|------|-----|---------|
| `app.py` | Web UI | Streamlit interface |
| `run.py` | CLI | Command-line tool |

### مستندات

| فایل | محتوا |
|------|-------|
| `README.md` | راهنمای کامل فارسی |
| `QUICKSTART.md` | شروع سریع |
| `CHANGELOG.md` | تاریخچه نسخه‌ها |

## 🎯 نقاط ورود (Entry Points)

1. **استفاده از Python API**:
   ```python
   from src.rag_system import RAGSystem
   ```

2. **استفاده از CLI**:
   ```bash
   python run.py [command]
   ```

3. **استفاده از Web UI**:
   ```bash
   streamlit run app.py
   ```

## 📊 آمار پروژه

- **تعداد کل فایل‌ها**: 20+
- **خطوط کد Python**: ~1500+
- **تعداد ماژول‌ها**: 4
- **تعداد مثال‌ها**: 2
- **سطح پوشش**: کامل

## 🔧 وابستگی‌ها

```
langchain        >= 0.1.0
chromadb         >= 0.4.22
ollama           >= 0.1.6
streamlit        >= 1.29.0
pypdf            >= 3.17.0
docx2txt         >= 0.8
```

## 🚀 نحوه استفاده

### 1. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### 2. بررسی سیستم
```bash
python run.py check
```

### 3. مقداردهی
```bash
python run.py init --path ./documents
```

### 4. پرسش
```bash
python run.py query "سوال شما؟"
```

---

**نکته**: این ساختار به صورت ماژولار طراحی شده و قابل توسعه است.
