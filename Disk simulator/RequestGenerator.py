import random
from Request import Request

def Poisson(SIZE, NUM_REQUESTS):
    requests = [0, 0]
    avg_seek = SIZE / 3.0
    util = 0.95
    lambda_rate = util / avg_seek
    current_time = 0

    for _ in range(NUM_REQUESTS):
        inter = random.expovariate(lambda_rate)
        current_time += int(inter)
        position = random.randint(0, SIZE)
        slack = int(random.expovariate(1.0 / (2 * avg_seek)))
        deadline = current_time + slack
        requests.append(Request(current_time, deadline, position))
    return requests


def HotSpot(SIZE, NUM_REQUESTS):
    requests = [0, 0]
    avg_seek = SIZE / 3.0
    util = 0.95
    lambda_rate = util / avg_seek
    current_time = 0

    hotspot_fraction = 0.05
    hotspot_prob = 0.5
    hotspot_size = max(1, int(SIZE * hotspot_fraction))
    hotspot_positions = random.sample(range(SIZE + 1), hotspot_size)

    for _ in range(NUM_REQUESTS):
        inter = random.expovariate(lambda_rate)
        current_time += int(inter)
        if random.random() < hotspot_prob:
            position = random.choice(hotspot_positions)
        else:
            position = random.randint(0, SIZE)
        slack = int(random.expovariate(1.0 / (2 * avg_seek)))
        deadline = current_time + slack
        requests.append(Request(current_time, deadline, position))

    return requests


def Sequential(SIZE, NUM_REQUESTS):
    requests = [0, 0]
    avg_seek = SIZE / 3.0
    util = 0.95
    lambda_rate = util / avg_seek
    current_time = 0

    run_mean = 16
    current_pos = random.randint(0, SIZE)
    run_remaining = 0
    direction = 1 

    for _ in range(NUM_REQUESTS):
        inter = random.expovariate(lambda_rate)
        current_time += int(inter)
        if run_remaining == 0:
            run_length = max(1, int(random.expovariate(1.0 / run_mean)))
            run_remaining = run_length
            direction = random.choice([-1, 1])
            current_pos = random.randint(0, SIZE)
        position = current_pos % (SIZE + 1)
        current_pos += direction
        run_remaining -= 1
        slack = int(random.expovariate(1.0 / (2 * avg_seek)))
        deadline = current_time + slack
        requests.append(Request(current_time, deadline, position))

    return requests


def ClusteredHotspot(SIZE, NUM_REQUESTS,hotspot_prob=0.8,hotspot_radius=None):

    if hotspot_radius is None:
        hotspot_radius = SIZE // 10

    requests = [0, 0]
    T = NUM_REQUESTS
    for _ in range(NUM_REQUESTS):
        btime = random.randint(0, T)
        if random.random() < hotspot_prob:
            center = 0 if random.random() < 0.5 else SIZE
            pos = center + random.randint(-hotspot_radius, hotspot_radius)
            position = max(0, min(SIZE, pos))
        else:
            position = random.randint(0, SIZE)
        slack = int(SIZE * 2)
        deadline = btime + slack
        requests.append(Request(btime, deadline, position))
    return requests
