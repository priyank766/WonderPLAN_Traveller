from .activities_agent import execute


async def run(payload):
    return await execute(payload)
