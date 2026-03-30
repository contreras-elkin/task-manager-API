from app.db.session import check_database
from app.core.dependencies import check_redis

async def get_health_status() -> dict:
    
    db_ok    = await check_database()
    redis_ok = await check_redis()
    all_ok   = db_ok and redis_ok

    return {
        "status": "ok" if all_ok else "degraded",
        "services": {
            "database": "connected" if db_ok    else "unavailable",
            "redis":    "connected" if redis_ok else "unavailable",
        },
    }