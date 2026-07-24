"""
Database layer for Savita's Birthday App.

Uses MongoDB Atlas if a `mongo_uri` is configured in Streamlit secrets
(.streamlit/secrets.toml). Otherwise it falls back to a local JSON file
(local_data.json) — handy for testing on your laptop before deploying,
or if you don't want to bother with a database at all.
"""

import json
import os
from datetime import datetime, timezone

import streamlit as st

LOCAL_DB_PATH = os.path.join(os.path.dirname(__file__), "local_data.json")

DEFAULT_DATA = {
    "meta": {"her_birthday": None},
    "wishes": [],       # [{"name": str, "message": str, "created_at": str}]
    "essay_lines": [],  # [{"author": str, "line": str, "created_at": str}]
    "photos": [],       # [{"filename", "content_type", "data_b64", "caption", "created_at"}]
}


def _mongo_uri_configured() -> bool:
    try:
        return bool(st.secrets.get("mongo_uri"))
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Local JSON fallback (zero external dependencies)
# ---------------------------------------------------------------------------

def _load_local():
    if not os.path.exists(LOCAL_DB_PATH):
        _save_local(DEFAULT_DATA)
        return json.loads(json.dumps(DEFAULT_DATA))
    with open(LOCAL_DB_PATH, "r") as f:
        return json.load(f)


def _save_local(data):
    with open(LOCAL_DB_PATH, "w") as f:
        json.dump(data, f, indent=2)


# ---------------------------------------------------------------------------
# MongoDB Atlas backend
# ---------------------------------------------------------------------------

@st.cache_resource(show_spinner=False)
def _get_mongo_client():
    from pymongo import MongoClient
    uri = st.secrets["mongo_uri"]
    return MongoClient(uri)


def _get_mongo_db():
    client = _get_mongo_client()
    db_name = st.secrets.get("mongo_db_name", "savita_birthday")
    return client[db_name]


# ---------------------------------------------------------------------------
# Public API — same interface regardless of backend
# ---------------------------------------------------------------------------

def get_meta():
    """Returns {"her_birthday": None | 23 | 24}"""
    if _mongo_uri_configured():
        db = _get_mongo_db()
        doc = db.meta.find_one({"_id": "state"})
        if not doc:
            db.meta.insert_one({"_id": "state", "her_birthday": None})
            return {"her_birthday": None}
        return {"her_birthday": doc.get("her_birthday")}
    else:
        return _load_local()["meta"]


def set_her_birthday(day: int):
    if _mongo_uri_configured():
        db = _get_mongo_db()
        db.meta.update_one(
            {"_id": "state"}, {"$set": {"her_birthday": day}}, upsert=True
        )
    else:
        data = _load_local()
        data["meta"]["her_birthday"] = day
        _save_local(data)


def add_wish(name: str, message: str):
    entry = {
        "name": name.strip(),
        "message": message.strip(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    if _mongo_uri_configured():
        _get_mongo_db().wishes.insert_one(entry)
    else:
        data = _load_local()
        data["wishes"].append(entry)
        _save_local(data)


def get_wishes():
    if _mongo_uri_configured():
        return list(_get_mongo_db().wishes.find({}, {"_id": 0}))
    else:
        return _load_local()["wishes"]


def add_essay_line(author: str, line: str):
    entry = {
        "author": author.strip(),
        "line": line.strip(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    if _mongo_uri_configured():
        _get_mongo_db().essay_lines.insert_one(entry)
    else:
        data = _load_local()
        data["essay_lines"].append(entry)
        _save_local(data)


def get_essay_lines():
    if _mongo_uri_configured():
        return list(_get_mongo_db().essay_lines.find({}, {"_id": 0}).sort("created_at", 1))
    else:
        return sorted(_load_local()["essay_lines"], key=lambda x: x["created_at"])


def add_photo(filename: str, content_type: str, data_b64: str, caption: str = ""):
    """Stores a photo as a base64 string. Fine for a handful of phone photos;
    keep individual images under a few MB (the app resizes uploads for you)."""
    entry = {
        "filename": filename,
        "content_type": content_type,
        "data_b64": data_b64,
        "caption": caption.strip(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    if _mongo_uri_configured():
        _get_mongo_db().photos.insert_one(entry)
    else:
        data = _load_local()
        data.setdefault("photos", []).append(entry)
        _save_local(data)


def get_photos():
    if _mongo_uri_configured():
        return list(_get_mongo_db().photos.find({}, {"_id": 0}).sort("created_at", 1))
    else:
        return sorted(_load_local().get("photos", []), key=lambda x: x["created_at"])