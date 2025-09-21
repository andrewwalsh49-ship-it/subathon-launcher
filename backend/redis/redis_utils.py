import redis
import time
import os

def wait_for_redis(host=None, port=6379, db=0):
    host = host or os.getenv("REDIS_HOST", "localhost")
    
    while True:
        try:
            r = redis.Redis(host=host, port=port, db=db, decode_responses=True)
            if r.ping():
                print("✅ Connected to Redis")
                if not r.exists("subathon_timer"):
                    r.set("subathon_timer", 3600)
                return r
        except redis.exceptions.ConnectionError:
            print("⏳ Waiting for Redis...")
            time.sleep(1)

def initialize_redis():
    return wait_for_redis()