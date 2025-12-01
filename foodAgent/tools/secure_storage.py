import os
import sqlite3
from cryptography.fernet import Fernet
from datetime import datetime

STORAGE_DIR = "secure_storage"
DB_FILE = os.path.join(STORAGE_DIR, "recipes.db")
ENC_FILE = os.path.join(STORAGE_DIR, "recipes.db.enc")
KEY_FILE = os.path.join(STORAGE_DIR, "key.key")

os.makedirs(STORAGE_DIR, exist_ok=True)


# -------------------------
# Encryption Key
# -------------------------
def load_or_generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return Fernet(key)

fernet = load_or_generate_key()


# -------------------------
# Encrypt / Decrypt DB
# -------------------------
def decrypt_db():
    if not os.path.exists(ENC_FILE):
        return

    with open(ENC_FILE, "rb") as f:
        encrypted = f.read()
    decrypted = fernet.decrypt(encrypted)

    with open(DB_FILE, "wb") as f:
        f.write(decrypted)


def encrypt_db():
    if not os.path.exists(DB_FILE):
        return

    with open(DB_FILE, "rb") as f:
        data = f.read()
    encrypted = fernet.encrypt(data)

    with open(ENC_FILE, "wb") as f:
        f.write(encrypted)

    os.remove(DB_FILE)


# -------------------------
# Initialize DB
# -------------------------
def init_db():
    decrypt_db()

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            timestamp TEXT,
            recipe_json TEXT
        )
    """)
    conn.commit()
    conn.close()

    encrypt_db()


# -------------------------
# Store Recipe
# -------------------------
def store_recipe(user_id, recipe_json):
    decrypt_db()

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO recipes (user_id, timestamp, recipe_json) VALUES (?, ?, ?)",
        (user_id, datetime.utcnow().isoformat(), recipe_json)
    )

    conn.commit()
    conn.close()
    encrypt_db()

    return {"status": "stored"}


# -------------------------
# Fetch Recipes for User
# -------------------------
def fetch_recipes(user_id):
    decrypt_db()

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute(
        "SELECT timestamp, recipe_json FROM recipes WHERE user_id=? ORDER BY timestamp DESC",
        (user_id,)
    )
    rows = cur.fetchall()

    conn.close()
    encrypt_db()

    return [{"timestamp": ts, "recipe": rec} for ts, rec in rows]


# Initialize DB at import
init_db()
