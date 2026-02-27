position = 0
import copy
import statistics

def fcfs(requests):
    requests = copy.deepcopy(requests)
    global position
    position = 0
    tick = 0
    completed_taks = 0
    total_distance = 0
    total_response = 0
    response_times = []
    assert len(requests) >= 4
    pending = sorted(requests[4:], key=lambda r: r.btime)
    for req in pending:
        if tick < req.btime:
            tick = req.btime
        distance = abs(position - req.position)
        if tick + distance > req.deadline:
            continue
        tick += distance
        position = req.position
        req.completion_time = tick
        response_time = req.completion_time - req.btime
        total_response += response_time
        response_times.append(response_time)
        completed_taks += 1
        total_distance += distance
        
    if completed_taks > 0:
        avg_seek = total_distance / completed_taks
        avg_resp = total_response / completed_taks
        p95_resp = sorted(response_times)[int(0.95 * (completed_taks - 1))]
        requests[0] = avg_seek
        requests[1] = completed_taks
        requests[2] = avg_resp
        requests[3] = p95_resp
    else:
        requests[0] = 0
        requests[1] = 0
        requests[2] = 0
        requests[3] = 0
    return requests

def ssft(requests):
    requests = copy.deepcopy(requests)
    global position
    position = 0
    tick = 0
    completed_taks = 0
    total_distance = 0
    total_response = 0
    response_times = []
    assert len(requests) >= 4
    pending = requests[4:].copy()

    while pending:
        available = [r for r in pending if r.btime <= tick]
        if available:
            req = min(available, key=lambda r: abs(position - r.position))
        else:
            req = min(pending, key=lambda r: r.btime)
            tick = req.btime

        distance = abs(position - req.position)
        if tick + distance > req.deadline:
            pending.remove(req)
            continue

        tick += distance
        total_distance += distance
        position = req.position
        req.completion_time = tick
        response_time = req.completion_time - req.btime
        total_response += response_time
        response_times.append(response_time)
        completed_taks += 1

        pending.remove(req)

    if completed_taks > 0:
        avg_seek = total_distance / completed_taks
        avg_resp = total_response / completed_taks
        p95_resp = sorted(response_times)[int(0.95 * (completed_taks - 1))]
        requests[0] = avg_seek
        requests[1] = completed_taks
        requests[2] = avg_resp
        requests[3] = p95_resp
    else:
        requests[0] = 0
        requests[1] = 0
        requests[2] = 0
        requests[3] = 0

    return requests

def scan(requests):
    requests = copy.deepcopy(requests)
    global position
    position = 0
    tick = 0
    completed_taks = 0
    total_distance = 0
    total_response = 0
    response_times = []
    assert len(requests) >= 4
    pending = requests[4:].copy()
    direction = 1  

    while pending:
        available = [r for r in pending if r.btime <= tick]
        if not available:
            next_req = min(pending, key=lambda r: r.btime)
            tick = next_req.btime
            available = [next_req]

        if direction == 1:
            candidates = [r for r in available if r.position >= position]
        else:
            candidates = [r for r in available if r.position <= position]

        if not candidates:
            direction *= -1
            continue

        req = min(candidates, key=lambda r: abs(position - r.position))
        distance = abs(position - req.position)
        if tick + distance > req.deadline:
            pending.remove(req)
            continue

        tick += distance
        total_distance += distance
        position = req.position
        req.completion_time = tick
        response_time = req.completion_time - req.btime
        total_response += response_time
        response_times.append(response_time)
        completed_taks += 1
        pending.remove(req)

    if completed_taks > 0:
        avg_seek = total_distance / completed_taks
        avg_resp = total_response / completed_taks
        p95_resp = sorted(response_times)[int(0.95 * (completed_taks - 1))]
        requests[0] = avg_seek
        requests[1] = completed_taks
        requests[2] = avg_resp
        requests[3] = p95_resp
    else:
        requests[0] = 0
        requests[1] = 0
        requests[2] = 0
        requests[3] = 0

    return requests

def cscan(requests):
    requests = copy.deepcopy(requests)
    global position
    position = 0
    tick = 0
    completed_taks = 0
    total_distance = 0
    total_response = 0
    response_times = []
    assert len(requests) >= 4
    pending = requests[4:].copy()

    while pending:
        available = [r for r in pending if r.btime <= tick]
        if not available:
            next_req = min(pending, key=lambda r: r.btime)
            tick = next_req.btime
            available = [next_req]

        candidates = [r for r in available if r.position >= position]
        if not candidates:
            position = 0
            continue

        req = min(candidates, key=lambda r: r.position - position)
        distance = abs(position - req.position)
        if tick + distance > req.deadline:
            pending.remove(req)
            continue

        tick += distance
        total_distance += distance
        position = req.position
        req.completion_time = tick
        response_time = req.completion_time - req.btime
        total_response += response_time
        response_times.append(response_time)
        completed_taks += 1
        pending.remove(req)

    if completed_taks > 0:
        avg_seek = total_distance / completed_taks
        avg_resp = total_response / completed_taks
        p95_resp = sorted(response_times)[int(0.95 * (completed_taks - 1))]
        requests[0] = avg_seek
        requests[1] = completed_taks
        requests[2] = avg_resp
        requests[3] = p95_resp
    else:
        requests[0] = 0
        requests[1] = 0
        requests[2] = 0
        requests[3] = 0

    return requests
