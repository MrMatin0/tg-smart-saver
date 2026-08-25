import asyncio
import logging
import os
import re
from datetime import datetime, timezone

from telethon import TelegramClient, events
from telethon.errors import FloodWaitError
from telethon.sessions import StringSession
from telethon.tl.types import MessageMediaDocument, MessageMediaPhoto

import config

DOWNLOAD_DIR = "downloads"
DOWNLOAD_RETRIES = 2
ALBUM_SCAN_LIMIT = 30
SAVE_CMD = os.getenv("SAVE_CMD", ".save")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
)
log = logging.getLogger("tg-saver")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

session = (
    StringSession(config.STRING_SESSION) if config.STRING_SESSION else config.SESSION_NAME
)
client = TelegramClient(session, config.API_ID, config.API_HASH)


def chat_title(event) -> str:
    chat = event.chat
    if chat is None:
        return str(event.chat_id)
    return (
        getattr(chat, "title", None)
        or getattr(chat, "first_name", None)
        or getattr(chat, "username", None)
        or str(event.chat_id)
    )


def ttl_of(message):
    media = message.media
    if isinstance(media, (MessageMediaPhoto, MessageMediaDocument)):
        ttl = getattr(media, "ttl_seconds", None)
        if ttl:
            return ttl
    return None


async def download_with_retry(message):
    for _ in range(DOWNLOAD_RETRIES):
        try:
            return await message.download_media(file=DOWNLOAD_DIR)
        except FloodWaitError as e:
            wait = e.seconds + 1
            log.warning("FloodWait: sleeping %ss", wait)
            await asyncio.sleep(wait)
        except Exception:
            log.exception("Download failed")
            return None
    return None


async def archive_messages(targets, label):
    paths = []
    try:
        for msg in targets:
            if not msg.media:
                continue
            path = await download_with_retry(msg)
            if path:
                paths.append(path)
        if not paths:
            return False
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        try:
            await client.send_file(
                "me",
                paths,
                caption=f"{label}\n🕒 {stamp}",
                force_document=False,
            )
        except FloodWaitError as e:
            wait = e.seconds + 1
            log.warning("FloodWait on upload: sleeping %ss", wait)
            await asyncio.sleep(wait)
            await client.send_file(
                "me",
                paths,
                caption=f"{label}\n🕒 {stamp}",
                force_document=False,
            )
        except Exception:
            log.exception("Upload failed (%s)", label)
            return False
        log.info("Archived %d file(s) -> Saved Messages", len(paths))
        return True
    finally:
        for path in paths:
            try:
                os.remove(path)
            except OSError:
                pass


@client.on(events.NewMessage())
async def ttl_hunter(event):
    if not ttl_of(event.message):
        return
    title = chat_title(event)
    log.info("TTL media detected in: %s", title)
    ok = await archive_messages([event.message], f"⏱ TTL | {title}")
    if not ok:
        log.error("Failed to catch TTL media in %s", title)


@client.on(events.NewMessage(outgoing=True, pattern=rf"^{re.escape(SAVE_CMD)}\s*$"))
async def save_command(event):
    reply = await event.get_reply_message()
    if reply is None:
        await event.edit(f"روی پیام موردنظر ریپلای کن و `{SAVE_CMD}` بزن")
        return

    targets = [reply]
    if reply.grouped_id:
        targets = [
            m
            async for m in client.iter_messages(
                event.chat_id,
                limit=ALBUM_SCAN_LIMIT,
                offset_id=reply.id + 1,
            )
            if m.grouped_id == reply.grouped_id
        ]
        targets.sort(key=lambda m: m.id)

    media_count = sum(1 for m in targets if m.media)
    if media_count == 0:
        await event.edit("این پیام مدیا نداره")
        return

    await event.edit(f"⏬ در حال ذخیره {media_count} فایل...")
    ok = await archive_messages(targets, f"💾 از {chat_title(event)}")
    if ok:
        await event.edit(f"✅ {media_count} فایل در Saved Messages ذخیره شد")
    else:
        await event.edit("❌ ذخیره ناموفق بود")


async def run():
    await client.start()
    me = await client.get_me()
    log.info(
        "Started as %s (id=%s)",
        getattr(me, "first_name", "?"),
        me.id,
    )
    mode = "StringSession" if config.STRING_SESSION else f"file:{config.SESSION_NAME}"
    log.info("Session mode: %s | Save command: %s", mode, SAVE_CMD)
    log.info("Listening for TTL media...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(run())
