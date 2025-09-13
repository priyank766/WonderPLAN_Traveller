import uvicorn
from fastapi import FastAPI
from dotenv import load_dotenv
import os
import asyncio

# Import all agent functions
from agents.flight_agent.task_manager import run as flight_run
from agents.stay_agent.task_manager import run as stay_run
from agents.activities_agent.task_manager import run as activities_run
from unified_host_task_manager import run as host_run

load_dotenv()
os.environ["GEMINI_API_KEY_NAME"] = "GEMINI_API_KEY_NAME"

app = FastAPI(title="Traveller Unified API", version="1.0.0")


@app.get("/")
async def root():
    return {"message": "Traveller Unified API - All services in one!"}


@app.post("/flight")
async def flight_endpoint(payload: dict):
    """Flight agent endpoint"""
    return await flight_run(payload)


@app.post("/stay")
async def stay_endpoint(payload: dict):
    """Stay agent endpoint"""
    return await stay_run(payload)


@app.post("/activities")
async def activities_endpoint(payload: dict):
    """Activities agent endpoint"""
    return await activities_run(payload)


@app.post("/run")
async def host_endpoint(payload: dict):
    """Host agent endpoint - coordinates all other agents"""
    return await host_run(payload)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "services": ["flight", "stay", "activities", "host"]}


if __name__ == "__main__":
    print("🌍 Starting Traveller Unified Server...")
    print("📋 Available endpoints:")
    print("   • GET  / - API info")
    print("   • POST /run - Host agent (main endpoint)")
    print("   • POST /flight - Flight agent")
    print("   • POST /stay - Stay agent")
    print("   • POST /activities - Activities agent")
    print("   • GET  /health - Health check")
    print("\n🚀 Server starting on http://localhost:8000")

    uvicorn.run("unified_server:app", host="0.0.0.0", port=8000, reload=True)
