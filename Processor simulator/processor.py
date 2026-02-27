import random
from process import Process

class Scheduler:
    def __init__(self, processes):
        self.processes = processes
        self.time = 0
        self.switches = 0

    def reset(self):
        self.time = 0
        self.switches = 0
        for process in self.processes:
            process.time_left = random.randint(1, 10)
            process.last_calculated = process.arrival_time
            process.start_time = None
            process.finish_time = None
            process.wait_time = 0 

    def fcfs(self):
        self.reset()
        processes = sorted(self.processes, key=lambda p: p.arrival_time)
        total_start_time = 0
        total_finish_time = 0

        for process in processes:
            if process.start_time is None:
                process.start_time = self.time

            wait_time = self.time - process.arrival_time
            process.wait_time = wait_time  # Wait time is the time from arrival to start
            total_start_time += process.start_time
            total_finish_time += self.time + process.time_left

            self.time += process.time_left
            self.switches += 1
            process.finish_time = self.time

        avg_start_time = total_start_time / len(processes)
        avg_finish_time = total_finish_time / len(processes)
        return avg_start_time, avg_finish_time, self.switches, self.time

    def sjf(self):
        self.reset()
        processes = sorted(self.processes, key=lambda p: (p.arrival_time, p.time_left))
        total_start_time = 0
        total_finish_time = 0

        while processes:
            ready_queue = [p for p in processes if p.arrival_time <= self.time]
            process = min(ready_queue, key=lambda p: p.time_left)
            processes.remove(process)
            
            if process.start_time is None:
                process.start_time = self.time

            wait_time = self.time - process.arrival_time
            process.wait_time += wait_time  # Track the wait time for each time process starts
            total_start_time += process.start_time
            total_finish_time += self.time + process.time_left

            self.time += process.time_left
            self.switches += 1
            process.finish_time = self.time

        avg_start_time = total_start_time / len(self.processes)
        avg_finish_time = total_finish_time / len(self.processes)
        return avg_start_time, avg_finish_time, self.switches, self.time

    def rr(self, quantum):
        self.reset()
        queue = [p for p in self.processes]
        total_wait_time = 0
        total_start_time = 0
        total_finish_time = 0

        while queue:
            process = queue.pop(0)
            process.last_calculated = self.time

            if process.arrival_time == 0:
                total_start_time += self.time

            if process.time_left > quantum:
                process.time_left -= quantum
                self.time += quantum
                process.arrival_time = self.time
                queue.append(process)
            else:
                self.time += process.time_left
                process.time_left = 0
                total_finish_time += self.time

            total_wait_time += self.time - process.arrival_time
            self.switches += 1

        avg_start_time = total_start_time / len(self.processes)
        avg_finish_time = total_finish_time / len(self.processes)
        return avg_start_time, avg_finish_time, self.switches, self.time

def generate_processes(num):
    processes = []
    for i in range(num):
        processes.append(Process(0))
    return processes

if __name__ == "__main__":
    num_processes = 10000
    processes = generate_processes(num_processes)

    scheduler = Scheduler(processes)

    # FCFS
    fcfs_start, fcfs_finish, fcfs_switches, fcfs_time = scheduler.fcfs()
    print(f"FCFS - Avg Start Time: {fcfs_start:.2f}, Avg Finish Time: {fcfs_finish:.2f}, Switches: {fcfs_switches}")

    # SJF
    sjf_start, sjf_finish, sjf_switches, sjf_time = scheduler.sjf()
    print(f"SJF - Avg Start Time: {sjf_start:.2f}, Avg Finish Time: {sjf_finish:.2f}, Switches: {sjf_switches}")

    # RR (Quantum)
    rr_start, rr_finish, rr_switches, rr_time = scheduler.rr(quantum=2)
    print(f"RR - Avg Start Time: {rr_start:.2f}, Avg Finish Time: {rr_finish:.2f}, Switches: {rr_switches}")