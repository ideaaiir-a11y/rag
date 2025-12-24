# 📝 راهنمای نصب و استفاده

## 🚀 نصب سریع

### گام 1: نصب Ollama

**Windows:**
```bash
# دانلود از https://ollama.ai/download
# یا استفاده از Chocolatey:
choco install ollama
```

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### گام 2: دانلود مدل‌ها

```bash
# مدل اصلی
ollama pull llama3.2

# مدل Embedding (ضروری)
ollama pull nomic-embed-text
```

### گام 3: نصب Python Dependencies

```bash
cd rag_ollama_project
pip install -r requirements.txt
```

---

## 🎯 استفاده سریع

### 1. اجرای مثال پایه

```bash
cd examples
python basic_usage.py
```

### 2. اجرای رابط وب

```bash
streamlit run app.py
```

### 3. استفاده در کد

```python
from src.rag_system import RAGSystem

# ایجاد سیستم
rag = RAGSystem(model_name="llama3.2")

# بارگذاری اسناد
rag.initialize_from_documents("./documents")

# پرسش
answer = rag.chat("سوال شما؟")
print(answer)
```

---

## ⚙️ پیکربندی

فایل `config.json` را ویرایش کنید:

```json
{
  "llm": {
    "model_name": "llama3.2",
    "temperature": 0.7
  },
  "embedding": {
    "model_name": "nomic-embed-text"
  }
}
```

---

## 🆘 عیب‌یابی

### Ollama اجرا نمی‌شود:
```bash
ollama serve
```

### مدل پیدا نمی‌شود:
```bash
ollama list
ollama pull llama3.2
```

### خطای ChromaDB:
```bash
pip install --upgrade chromadb
```

---

## 📚 مستندات کامل

فایل README.md را مطالعه کنید.

---

**موفق باشید! 🎉**
