import random

class Task:
    def __init__(self, b_time):
        self.b_time = b_time
        self.processing_power = random.randint(3, 15)
        self.processing_time = random.randint(1, 10)