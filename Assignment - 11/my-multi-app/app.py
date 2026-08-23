import os
import time

import redis
from flask import Flask

app = Flask(__name__)
redis_client = redis.Redis(host=os.getenv('REDIS_HOST', 'redis'), port=6379, decode_responses=True)


@app.route('/')
def home():
    for attempt in range(10):
        try:
            count = redis_client.incr('hits')
            return f"Hello from Raghav's DevOps Lab! Visits: {count}"
        except redis.exceptions.ConnectionError:
            if attempt == 9:
                raise
            time.sleep(1)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
