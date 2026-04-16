from pymongo import MongoClient
import os

_client = None
_db = None


def get_db():
    global _client, _db
    if _db is None:
        mongo_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        _client = MongoClient(mongo_uri)
        _db = _client["pipecat_agents"]
    return _db


def get_bot_config(bot_id: str) -> dict:
    db = get_db()
    config = db["bot_configs"].find_one({"bot_id": bot_id})
    if not config:
        raise ValueError(f"Bot config not found for bot_id: {bot_id}")
    return config

