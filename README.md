# Sibillo Bot 🥸

ربات ساده‌ی سیبیلو برای سروش‌پلاس.

## فایل‌ها
- `main_sibillo.py` اجرای ربات و دریافت پیام‌ها
- `sibillo_responses.py` بانک جواب‌های بامزه
- `requirements.txt` وابستگی‌ها
- `.github/workflows/main.yml` اجرای ربات با GitHub Actions

## راه‌اندازی
1. همه فایل‌ها و پوشه‌ها را در ریشه‌ی Repository قرار بده.
2. در GitHub وارد Settings → Secrets and variables → Actions شو.
3. یک Repository secret با نام `SOROUSH_BOT_TOKEN` بساز و توکن ربات سروش‌پلاس را در مقدار آن قرار بده.
4. وارد Actions شو، workflow با نام `Sibillo Bot` را انتخاب کن و روی Run workflow بزن.

نکته: این نسخه فعلاً پاسخ‌های تصادفی از بانک آماده می‌فرستد؛ هنوز به مدل هوش مصنوعی متصل نیست و پاسخ دانشی آزاد به هر سؤال نمی‌دهد.
