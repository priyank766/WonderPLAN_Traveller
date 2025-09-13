from agents.flight_agent.task_manager import run as flight_run
from agents.stay_agent.task_manager import run as stay_run
from agents.activities_agent.task_manager import run as activities_run


async def run(payload):
    """Run the host agent by directly calling other agents (no HTTP calls)"""
    # 👀 Print what the host agent is sending
    print("🚀 Incoming payload:", payload)

    # Call agents directly instead of via HTTP
    flights = await flight_run(payload)
    stay = await stay_run(payload)
    activities = await activities_run(payload)

    # 🧾 Log outputs
    print("📦 flights:", flights)
    print("📦 stay:", stay)
    print("📦 activities:", activities)

    # 🛡 Ensure all are dicts before access
    flights = flights if isinstance(flights, dict) else {}
    stay = stay if isinstance(stay, dict) else {}
    activities = activities if isinstance(activities, dict) else {}

    return {
        "flights": flights.get("flights", "No flights returned."),
        "stay": stay.get("stays", "No stay options returned."),
        "activities": activities.get("activities", "No activities found."),
    }
