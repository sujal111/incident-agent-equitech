from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings


_client = None
db = None


def init_db():
global _client, db
_client = AsyncIOMotorClient(settings.MONGO_URI)
db = _client[settings.DB_NAME]


# helper to convert inserted id to string
from bson import ObjectId


def oid_to_str(doc: dict):
if not doc:
return doc
if "_id" in doc:
doc["_id"] = str(doc["_id"])
return doc