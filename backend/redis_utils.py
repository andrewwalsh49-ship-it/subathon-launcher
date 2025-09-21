import redis
import os

def initialize_redis():
    host = os.getenv("REDIS_HOST", "localhost")
    port = int(os.getenv("REDIS_PORT", 6379))
    db = int(os.getenv("REDIS_DB", 0))

    try:
        r = redis.Redis(host=host, port=port, db=db, decode_responses=True)
        r.ping()  # Test connection
        print("✅ Connected to Redis")
        return r
    except redis.ConnectionError as e:
        print(f"❌ Redis connection failed: {e}")
        raise