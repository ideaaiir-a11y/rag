"""
ماژول Ollama LLM
مسئول ارتباط با Ollama و تولید پاسخ
"""

from typing import Optional, List
from langchain_ollama import OllamaLLM as LangchainOllamaLLM
from langchain_core.callbacks import CallbackManager, StreamingStdOutCallbackHandler


class OllamaLLM:
    """کلاس مدیریت مدل زبانی Ollama"""

    def __init__(
        self,
        model_name: str = "llama3.2",
        base_url: str = "http://localhost:11434",
        temperature: float = 0.7,
        streaming: bool = False
    ):
        """
        مقداردهی اولیه

        Args:
            model_name: نام مدل Ollama
            base_url: آدرس سرور Ollama
            temperature: پارامتر خلاقیت (0-1)
            streaming: فعال‌سازی پاسخ جریانی
        """
        self.model_name = model_name
        self.base_url = base_url
        self.temperature = temperature

        # تنظیم Callback برای Streaming
        callback_manager = None
        if streaming:
            callback_manager = CallbackManager([StreamingStdOutCallbackHandler()])

        # ایجاد مدل
        self.llm = LangchainOllamaLLM(
            model=model_name,
            base_url=base_url,
            temperature=temperature,
            callbacks=[StreamingStdOutCallbackHandler()] if streaming else None
        )

        print(f"✅ مدل Ollama آماده است: {model_name}")

    def generate(self, prompt: str) -> str:
        """
        تولید پاسخ از مدل

        Args:
            prompt: متن ورودی

        Returns:
            پاسخ تولید شده
        """
        try:
            response = self.llm.invoke(prompt)
            return response

        except Exception as e:
            raise Exception(f"خطا در تولید پاسخ: {str(e)}")

    def generate_with_context(
        self,
        question: str,
        context: str,
        system_prompt: Optional[str] = None
    ) -> str:
        """
        تولید پاسخ با استفاده از Context

        Args:
            question: سوال کاربر
            context: اطلاعات زمینه (Context)
            system_prompt: دستورالعمل سیستم

        Returns:
            پاسخ تولید شده
        """
        if system_prompt is None:
            system_prompt = """تو یک دستیار هوشمند هستی که بر اساس اطلاعات داده شده به سوالات پاسخ می‌دهی.
از اطلاعات Context برای پاسخ استفاده کن.
اگر پاسخ در Context نیست، به صراحت بگو که نمی‌دانی.
پاسخ را به زبان فارسی و واضح بده."""

        prompt = f"""{system_prompt}

Context (اطلاعات مرجع):
{context}

سوال:
{question}

پاسخ:"""

        return self.generate(prompt)

    def get_llm(self):
        """دریافت شیء LLM برای استفاده در زنجیره‌ها"""
        return self.llm


class RAGPromptTemplate:
    """الگوهای Prompt برای RAG"""

    @staticmethod
    def get_qa_prompt() -> str:
        """الگوی پرسش و پاسخ"""
        return """تو یک دستیار هوشمند هستی که بر اساس اطلاعات داده شده پاسخ می‌دهی.

قوانین:
1. فقط از اطلاعات Context استفاده کن
2. اگر پاسخ در Context نیست، بگو "اطلاعاتی در اسناد موجود نیست"
3. پاسخ را کامل و دقیق بده
4. از زبان فارسی استاندارد استفاده کن

Context:
{context}

سوال: {question}

پاسخ:"""

    @staticmethod
    def get_summarization_prompt() -> str:
        """الگوی خلاصه‌سازی"""
        return """متن زیر را خلاصه کن و نکات کلیدی را استخراج کن:

متن:
{text}

خلاصه:"""

    @staticmethod
    def get_conversational_prompt() -> str:
        """الگوی گفتگویی"""
        return """تو یک دستیار هوشمند و دوستانه هستی.
بر اساس تاریخچه گفتگو و اطلاعات جدید، پاسخ بده.

تاریخچه:
{chat_history}

اطلاعات جدید:
{context}

سوال جدید: {question}

پاسخ:"""


if __name__ == "__main__":
    # تست ماژول
    try:
        llm = OllamaLLM(model_name="llama3.2")
        print("ماژول Ollama LLM آماده است ✅")

        # تست ساده
        response = llm.generate("سلام! چطوری؟")
        print(f"\nپاسخ تست: {response}")

    except Exception as e:
        print(f"خطا: {e}")
