from telethon.sessions import StringSession
from telethon.sync import TelegramClient

api_id = int(input("API_ID: ").strip())
api_hash = input("API_HASH: ").strip()

print("Logging in... check your Telegram for the code.")
with TelegramClient(StringSession(), api_id, api_hash) as c:
    me = c.get_me()
    print("\nLogged in as:", getattr(me, "first_name", "?"), f"(id={me.id})")
    print("\n--- STRING_SESSION (keep this SECRET!) ---")
    print(c.session.save())
