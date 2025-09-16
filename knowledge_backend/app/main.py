from fastapi import FastAPI
# Make sure to import the new router
from app.api.v1 import router_ingest, router_knowledge

app = FastAPI(
    title="Knowledge Weaver API",
    description="API for building and querying a hybrid Knowledge Graph.",
    version="1.0.0"
)

# Include the API routers
app.include_router(router_ingest.router, prefix="/api/v1", tags=["Ingestion"])
# Add the new router here
app.include_router(router_knowledge.router, prefix="/api/v1", tags=["Knowledge"])

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the Knowledge Weaver API"}