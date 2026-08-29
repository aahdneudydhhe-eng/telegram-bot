# Telegram Salam Bot

یک ربات سادهٔ تلگرام که در پاسخ به دستور `/start` پیام `سلام` را ارسال می‌کند.

## اجرای محلی

Python 3.10 یا جدیدتر کافی است و وابستگی خارجی وجود ندارد.

```bash
export TELEGRAM_BOT_TOKEN="توکن-جدید-ربات"
python bot.py
```

توکن را داخل کد یا GitHub قرار ندهید. فایل `.env` نیز توسط Git نادیده گرفته می‌شود.

## تست

```bash
python -m unittest -v
```

## دیپلوی روی Render

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/aahdneudydhhe-eng/telegram-bot/tree/arena/01a04b4f-telegram-bot)

روی دکمه بالا بزنید، مقدار `TELEGRAM_BOT_TOKEN` را وارد کنید و Deploy را تأیید کنید.

1. این مخزن را به Render متصل کنید.
2. با Blueprint موجود در `render.yaml` یک سرویس بسازید.
3. در تنظیمات سرویس، متغیر محرمانهٔ `TELEGRAM_BOT_TOKEN` را با **توکن جدید** مقداردهی کنید.
4. سرویس را Deploy کنید.

این ربات با long polling کار می‌کند و به دامنه یا webhook نیاز ندارد.
