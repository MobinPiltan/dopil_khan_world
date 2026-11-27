پروژه وب فارسی دنیای دوپیل خان کبیر

راه‌اندازی محلی:
1) Python 3.10 یا جدیدتر نصب کنید.
2) در پوشه پروژه اجرا کنید: pip install -r requirements.txt
3) اجرا: python app.py
4) مرورگر: http://127.0.0.1:5000

صفحات:
/ صفحه اصلی
/kingdom قلمرو
/khan خان کبیر
/chronicles سالنامه
/gallery گالری
/council شورا
/robots.txt فایل robots
/sitemap.xml نقشه سایت

آماده انتشار روی Render (پلن رایگان):
- این پروژه Flask است و Procfile اجرای Gunicorn را مشخص کرده.
- در Render یک Web Service بسازید و Repository گیت‌هاب را متصل کنید.
- Build Command: pip install -r requirements.txt
- Start Command: gunicorn app:app --bind 0.0.0.0:$PORT
- Instance Type: Free
- پس از انتشار، robots.txt و sitemap.xml را از دامنه Render بررسی کنید.

محدودیت: ساخت حساب، ایجاد repository، اتصال Render، پذیرش شرایط سرویس و انتخاب نام URL به دسترسی صاحب حساب نیاز دارد؛ این موارد از این محیط قابل انجام نیست. پلن رایگان Render ممکن است پس از ۱۵ دقیقه بی‌فعالیتی بخوابد و بازدید اول دیرتر لود شود.
