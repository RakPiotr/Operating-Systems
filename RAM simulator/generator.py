import random

def generate_sequence(x: int, y: int):
    seq = []
    for _ in range(x):
        seq.append(random.randint(1, y))
    return seq