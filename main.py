from mcp_tools import *

from mcp_tools.mcp_instance import mcp
from fastapi import FastAPI, Depends
from db.session import SessionLocal

# ============== Supabase Database Dependency ==============

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ============== Initialize MCP Tools ==============

mcp_app = mcp.http_app('/mcp')

# ============== FastAPI Application ==============

app = FastAPI(
    title="Brad MCP Backend",
    description="A production-ready FastAPI backend for restaurant MCPs using FastMCP.",
    version="1.0.0",
    lifespan=mcp_app.lifespan
)

# ============== Mount MCP Application ==============

app.mount("/memory", mcp_app)