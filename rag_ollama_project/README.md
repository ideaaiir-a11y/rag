# 🚀 سیستم RAG با Ollama

یک سیستم **RAG (Retrieval-Augmented Generation)** کامل و حرفه‌ای با استفاده از **Ollama** و **Python** برای اجرای مدل‌های زبانی محلی.

## 📋 فهرست مطالب
- [معرفی](#معرفی)
- [ویژگی‌ها](#ویژگیها)
- [پیش‌نیازها](#پیشنیازها)
- [نصب](#نصب)
- [راه‌اندازی سریع](#راهاندازی-سریع)
- [راهنمای استفاده](#راهنمای-استفاده)
- [ساختار پروژه](#ساختار-پروژه)
- [پیکربندی](#پیکربندی)

---

## 🎯 معرفی

این پروژه یک سیستم RAG کامل است که به شما امکان می‌دهد:
- اسناد خود را بارگذاری کنید (PDF, DOCX, TXT)
- از مدل‌های زبانی محلی Ollama استفاده کنید
- سوالات خود را از اسناد بپرسید و پاسخ دقیق دریافت کنید
- بدون نیاز به اینترنت و با حفظ حریم خصوصی کار کنید

---

## ✨ ویژگی‌ها

- ✅ پشتیبانی از فرمت‌های مختلف (PDF, DOCX, TXT)
- ✅ استفاده از مدل‌های محلی Ollama
- ✅ Vector Database با ChromaDB
- ✅ پشتیبانی از زبان فارسی
- ✅ رابط خط فرمان و رابط وب (Streamlit)
- ✅ ذخیره دائمی اطلاعات
- ✅ قابلیت افزودن اسناد جدید
- ✅ نمایش منابع مرجع

---

## 📦 پیش‌نیازها

### 1️⃣ نصب Ollama

**Windows:**
```bash
# دانلود از سایت رسمی:
https://ollama.ai/download

# یا نصب با Chocolatey:
choco install ollama
```

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### 2️⃣ دانلود مدل‌ها

```bash
# مدل اصلی برای تولید پاسخ
ollama pull llama3.2

# مدل Embedding (اجباری)
ollama pull nomic-embed-text
```

### 3️⃣ Python 3.9+

مطمئن شوید Python نصب است:
```bash
python --version
```

---

## 🔧 نصب

### 1. کلون کردن پروژه
```bash
cd rag_ollama_project
```

### 2. ایجاد محیط مجازی (اختیاری اما توصیه می‌شود)
```bash
python -m venv venv

# فعال‌سازی در Windows:
venv\Scripts\activate

# فعال‌سازی در Linux/Mac:
source venv/bin/activate
```

### 3. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

---

## 🚀 راه‌اندازی سریع

### 1️⃣ آماده‌سازی اسناد
اسناد خود را در پوشه `documents` قرار دهید:
```
documents/
  ├── document1.pdf
  ├── document2.docx
  └── notes.txt
```

### 2️⃣ اجرای مثال پایه
```bash
cd src
python rag_system.py
```

### 3️⃣ استفاده در کد Python
```python
from rag_system import RAGSystem

# ایجاد سیستم
rag = RAGSystem(model_name="llama3.2")

# بارگذاری اسناد
rag.initialize_from_documents("../documents")

# پرسش
answer = rag.chat("سوال شما چیست؟")
print(answer)
```

### 4️⃣ اجرای رابط وب
```bash
cd ..
streamlit run app.py
```

سپس به آدرس `http://localhost:8501` بروید.

---

## 📖 راهنمای استفاده

### استفاده پایه

```python
from src.rag_system import RAGSystem

# 1. ایجاد سیستم RAG
rag = RAGSystem(
    model_name="llama3.2",
    embedding_model="nomic-embed-text",
    chunk_size=500
)

# 2. بارگذاری اسناد (اولین بار)
rag.initialize_from_documents("./documents")

# یا بارگذاری Vector Store موجود
# rag.load_existing_vectorstore()

# 3. پرسش ساده
answer = rag.chat("خلاصه این اسناد چیست؟")
print(answer)

# 4. پرسش با منابع
result = rag.query(
    question="موضوع اصلی چیست؟",
    k=3,  # تعداد اسناد مرتبط
    return_sources=True
)

print("پاسخ:", result["answer"])
print("منابع:", len(result["sources"]))
```

### افزودن اسناد جدید

```python
# افزودن فایل جدید
rag.add_documents("./new_document.pdf")

# افزودن پوشه جدید
rag.add_documents("./new_documents_folder")
```

### دریافت منابع با امتیاز

```python
sources = rag.get_sources_with_scores(
    question="سوال شما",
    k=5
)

for doc, score in sources:
    print(f"امتیاز: {score}")
    print(f"محتوا: {doc.page_content[:100]}...")
```

---

## 📁 ساختار پروژه

```
rag_ollama_project/
│
├── src/                          # کدهای اصلی
│   ├── document_processor.py     # پردازش اسناد
│   ├── vector_store.py           # Vector Database
│   ├── ollama_llm.py             # مدل زبانی
│   └── rag_system.py             # سیستم کامل RAG
│
├── examples/                     # مثال‌های کاربردی
│   ├── basic_usage.py           # استفاده پایه
│   ├── advanced_usage.py        # استفاده پیشرفته
│   └── batch_processing.py      # پردازش دسته‌ای
│
├── documents/                    # پوشه اسناد نمونه
│   └── sample.txt
│
├── data/                         # ذخیره Vector Store
│   └── chroma_db/
│
├── app.py                        # رابط وب Streamlit
├── config.json                   # فایل پیکربندی
├── requirements.txt              # وابستگی‌ها
└── README.md                     # این فایل
```

---

## ⚙️ پیکربندی

فایل `config.json` را ویرایش کنید:

```json
{
  "llm": {
    "model_name": "llama3.2",
    "temperature": 0.7,
    "base_url": "http://localhost:11434"
  },
  "embedding": {
    "model_name": "nomic-embed-text"
  },
  "vectorstore": {
    "persist_directory": "./data/chroma_db",
    "collection_name": "rag_documents"
  },
  "document_processing": {
    "chunk_size": 500,
    "chunk_overlap": 50
  },
  "retrieval": {
    "top_k": 3
  }
}
```

---

## 🎨 رابط وب Streamlit

رابط وب شامل:
- 📤 آپلود فایل
- 💬 چت با اسناد
- 📊 نمایش منابع
- ⚙️ تنظیمات پیشرفته

```bash
streamlit run app.py
```

---

## 🛠️ عیب‌یابی

### مشکل اتصال به Ollama
```bash
# بررسی وضعیت Ollama
ollama list

# راه‌اندازی دوباره
ollama serve
```

### مشکل Embedding
```bash
# دانلود دوباره مدل Embedding
ollama pull nomic-embed-text
```

### مشکل ChromaDB
```bash
# حذف و ایجاد دوباره
rm -rf data/chroma_db
```

---

## 📚 منابع مفید

- [مستندات Ollama](https://ollama.ai/docs)
- [مستندات LangChain](https://python.langchain.com)
- [مستندات ChromaDB](https://docs.trychroma.com)
- [Streamlit](https://docs.streamlit.io)

---

## 🤝 مشارکت

این پروژه متن‌باز است و مشارکت شما را خوش‌آمد می‌گوییم!

---

## 📝 لایسنس

MIT License - برای جزئیات بیشتر فایل LICENSE را ببینید.

---

## 👨‍💻 سازنده

**Fellou AI Agent**
- تاریخ: 2025
- نسخه: 1.0.0

---

## 🌟 حمایت

اگر این پروژه برایتان مفید بود، یک ⭐ بدهید!

---

**راهنمای سریع:**
1. نصب Ollama ✅
2. دانلود مدل‌ها ✅
3. نصب وابستگی‌ها ✅
4. اجرای پروژه ✅
5. لذت ببرید! 🎉
