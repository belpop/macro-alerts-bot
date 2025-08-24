import asyncio
from keep_alive import keep_alive
from scheduler import run_scheduler

if __name__ == "__main__":
    keep_alive()
    asyncio.run(run_scheduler())
