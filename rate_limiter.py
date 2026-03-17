from time import time

RATE_LIMIT = 5
requests = {}

def check_rate_limit(user: str):
    now = time()
    window = 60

    if user not in requests:
        requests[user] = []

    requests[user] = [t for t in requests[user] if now - t < window]

    if len(requests[user]) >= RATE_LIMIT:
        return False

    requests[user].append(now)
    return True
