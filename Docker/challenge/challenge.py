from flask import Flask
import redis                     # the Python library for talking to Redis
import os                        # lets us read environment variables

app = Flask(__name__)

# Connect to Redis
# host = the Redis service name in docker-compose.yml (same rule as MySQL)
# 6379 = Redis's default port
r = redis.Redis(
    host=os.environ.get("REDIS_HOST", "redis"),
    port=int(os.environ.get("REDIS_PORT", 6379))
)

@app.route('/')
def home():
    return 'Welcome to the CoderCo Containers Challenge!'

@app.route('/count')
def count():
    visits = r.incr('visits')    # add 1 to the key "visits" and get the new number back
    return f'This page has been visited {visits} times.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)