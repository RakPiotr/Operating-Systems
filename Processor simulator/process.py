import random

class Process:
    _id_counter = 1

    def __init__(self, arrival_time):
        self.id = Process._id_counter
        Process._id_counter += 1
        self.arrival_time = arrival_time
        self.time_left = random.randint(1, 10)
        self.last_calculated = arrival_time

    def run(self):
        self.time_left -= 1