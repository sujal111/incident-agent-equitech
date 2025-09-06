from fastapi import APIRouter, HTTPException, Depends
from ...models.incident import Incident
from ...db_client import db, init_db, oid_to_str
from ...agents.manager import AgentManager


router = APIRouter()


@router.post("/v1/incidents/")
async def create_incident(payload: Incident):
doc = payload.dict()
res = await db.incidents.insert_one(doc)
inserted = await db.incidents.find_one({"_id": res.inserted_id})
inserted = oid_to_str(inserted)
# spawn asynchronous agent flow (non-blocking)
# Note: we await here for demo so logs appear in container output; in production use background tasks / queue
await AgentManager.handle_new_incident(inserted)
return {"ok": True, "incident": inserted}


@router.get("/v1/incidents/{incident_id}")
async def get_incident(incident_id: str):
from bson import ObjectId
try:
oid = ObjectId(incident_id)
except Exception:
raise HTTPException(status_code=400, detail="invalid id")
doc = await db.incidents.find_one({"_id": oid})
if not doc:
raise HTTPException(status_code=404, detail="Incident not found")
return oid_to_str(doc)