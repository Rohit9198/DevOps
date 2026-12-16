
from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis-server")

cache = redis.Redis(
    host=redis_host,
    port=6379,
    decode_responses=True,
    socket_connect_timeout=3,
    socket_timeout=3
)


@app.route("/")
def home():
    count = cache.incr("visitors")

    return f"""
    <html>
        <head>
            <title>Docker Networking</title>
        </head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Welcome to Docker Networking!</h1>
            <h2>Flask + Redis Application</h2>
            <h1>Total Visits: {count}</h1>
            <p>Flask is communicating with Redis.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    try:
        cache.ping()
        return {"status": "healthy", "redis": "connected"}
    except redis.RedisError:
        return {"status": "unhealthy", "redis": "disconnected"}, 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
