import os
import sys

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

API_ID = os.getenv("API_ID", "").strip()
API_HASH = os.getenv("API_HASH", "").strip()
STRING_SESSION = os.getenv("STRING_SESSION", "").strip()
SESSION_NAME = os.getenv("SESSION_NAME", "saver_session")

_missing = [n for n, v in [("API_ID", API_ID), ("API_HASH", API_HASH)] if not v]
if _missing:
    sys.exit(f"[config] Missing env vars: {', '.join(_missing)} (see .env.example)")

try:
    API_ID = int(API_ID)
except ValueError:
    sys.exit("[config] API_ID must be an integer")
