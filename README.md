# tg-smart-saver

[English](#english) | [فارسی](#فارسی)

---

## English

A Telegram **userbot** that automatically catches and archives **TTL media** (self-destructing photos/videos) and lets you save any media to your **Saved Messages** with a simple command.

Built with [Telethon](https://docs.telethon.dev/), ready to deploy on [Railway](https://railway.app/) or run locally / in Docker.

### ✨ Features

- **⏱ TTL Hunter** — instantly detects photos/videos with a self-destruct timer in any chat, downloads them, and forwards them to your *Saved Messages* before they disappear.
- **💾 `.save` command** — reply to any media message with `.save` to copy it into your Saved Messages.
  - Works on **albums**: replying to one item of an album saves the whole album.
- **Smart session handling** — login via `StringSession` (recommended for servers) or a session file.
- **FloodWait handling & download retry** built-in.
- Lightweight: single Python process, no database.

### ⚙️ How it works

1. The bot listens to all new messages of your account.
2. If a message contains TTL media → it is downloaded locally and re-uploaded to your Saved Messages (then the temp file is deleted).
3. If you send `.save` as a reply to a media message → the same archiving flow runs for that message (or its whole album).

### 📋 Requirements

- Python **3.10+** (Docker image uses 3.12)
- A Telegram account
- `API_ID` and `API_HASH` from [my.telegram.org](https://my.telegram.org/) → *API development tools*

### 🚀 Setup

```bash
git clone https://github.com/MrMatin0/tg-smart-saver.git
cd tg-smart-saver
pip install -r requirements.txt
cp .env.example .env   # then fill in your values
```

Generate a `StringSession` (recommended):

```bash
python gen_session.py
```

Run:

```bash
python main.py
```

### 🐳 Docker

```bash
docker build -t tg-smart-saver .
docker run -d --name tg-smart-saver \
  -e API_ID=123456 \
  -e API_HASH=abcdef123456 \
  -e STRING_SESSION=your_string_session \
  tg-smart-saver
```

### ☁️ Deploy on Railway

1. Push this repo to GitHub and create a new project from your repo on [Railway](https://railway.app/).
2. Add the environment variables below (`railway.json` already configures the Dockerfile build + restart policy).
3. Deploy.

### 🔧 Environment variables

| Variable         | Required | Default          | Description                                        |
| ---------------- | -------- | ---------------- | -------------------------------------------------- |
| `API_ID`         | ✅       | —                | Telegram API ID ([my.telegram.org](https://my.telegram.org/)) |
| `API_HASH`       | ✅       | —                | Telegram API Hash                                  |
| `STRING_SESSION` | optional | —                | Telethon StringSession (recommended for hosting)   |
| `SESSION_NAME`   | optional | `saver_session`  | Session file name (used when no string session)    |
| `SAVE_CMD`       | optional | `.save`          | Command used to save replied-to media              |

### 📱 Usage

| Action | Result |
| ------ | ------ |
| TTL photo/video received in any chat | Auto-saved to **Saved Messages** |
| Reply to a media message with `.save` | Media copied to **Saved Messages** |
| Reply to an album item with `.save` | Entire album saved |

> ⚠️ **Disclaimer:** Use only with your own account. Saving self-destructing media may violate the privacy expectations of the sender — use responsibly. Your account must comply with Telegram's ToS; abusive usage can lead to account restrictions.

---

## فارسی

یک **یوزربات** تلگرام که به‌صورت خودکار مدیاهای **TTL** (عکس/ویدیوهای یک‌بارمشاهده و خودتخریب‌شو) رو شکار می‌کنه، و با یک دستور ساده هر مدیایی رو توی **پیام‌های ذخیره‌شده (Saved Messages)** کپی می‌کنه.

ساخته‌شده با [Telethon](https://docs.telethon.dev/) و آماده دیپلوی روی [Railway](https://railway.app/) یا اجرای محلی / داکر.

### ✨ امکانات

- **⏱ شکارچی TTL** — عکس‌ها و ویدیوهای خودتخریب‌شو رو در هر چتی تشخیص می‌ده، دانلود می‌کنه و قبل از حذف شدن توی *Saved Messages* ذخیره می‌کنه.
- **💾 دستور `.save`** — روی هر پیام مدیا ریپلای کن و `.save` بزن تا توی پیام‌های ذخیره‌شده‌ات کپی بشه.
  - روی **آلبوم‌ها** هم کار می‌کنه: ریپلای روی یکی از آیتم‌های آلبوم، کل آلبوم رو ذخیره می‌کنه.
- **مدیریت هوشمند سشن** — ورود با `StringSession` (برای سرور توصیه می‌شه) یا فایل سشن.
- مدیریت FloodWait و تلاش مجدد برای دانلود.
- سبک: یک پروسه پایتون، بدون دیتابیس.

### 🚀 راه‌اندازی

۱. از [my.telegram.org](https://my.telegram.org/) بخش *API development tools* مقدار `API_ID` و `API_HASH` بگیر.

۲. نصب و اجرا:

```bash
git clone https://github.com/MrMatin0/tg-smart-saver.git
cd tg-smart-saver
pip install -r requirements.txt
cp .env.example .env    # مقادیر را پر کن
python gen_session.py   # ساخت STRING_SESSION
python main.py
```

### ☁️ دیپلوی روی Railway

ریپو رو به گیت‌هاب وصل کن، در [Railway](https://railway.app/) یک پروژه جدید بساز و متغیرهای محیطی (`API_ID`، `API_HASH`، `STRING_SESSION`) رو اضافه کن. تنظیمات `railway.json` از قبل آماده‌ست.

### 📱 استفاده

| کار | نتیجه |
| --- | ----- |
| دریافت عکس/ویدیوی TTL در هر چت | خودکار در **Saved Messages** ذخیره می‌شه |
| ریپلای روی پیام مدیا با `.save` | مدیا کپی می‌شه به **Saved Messages** |
| ریپلای روی یکی از آیتم‌های آلبوم با `.save` | کل آلبوم ذخیره می‌شه |

> ⚠️ **توجه:** فقط با اکانت خودت استفاده کن. ذخیره مدیای خودتخریب‌شو ممکنه حریم خصوصی فرستنده رو نقض کنه؛ مسئولانه استفاده کن. استفادهٔ نادرست ممکنه منجر به محدود شدن اکانت تلگرامت بشه.
