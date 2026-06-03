from backend.extensions import redis_client

def cache_set(key, value, expire=3600):
    redis_client.set(key, value, ex=expire)

def cache_get(key):
    return redis_client.get(key)