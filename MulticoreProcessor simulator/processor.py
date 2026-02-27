import core
import random
import copy

class Processor:
    def __init__(self, num_cores, task_per_core, threshold, max_probes, p, mode, time):
        self.num_cores = num_cores
        self.task_per_core = task_per_core
        self.mode = mode
        self.time = time

        # Algorithm parameters
        self.threshold = threshold
        self.max_probes = max_probes
        self.p = p

        # Distribute tasks with stronger locality when using mode 1: select 3 hotspot cores
        if mode == 1:
            total_tasks = self.num_cores * self.task_per_core
            # Choose up to 3 cores as hotspots
            hotspot_count = min(3, self.num_cores)
            hotspots = random.sample(range(self.num_cores), hotspot_count)
            # Allocate 70% of tasks to hotspots, 30% to the others
            hotspot_tasks = int(total_tasks * 0.7)
            other_tasks = total_tasks - hotspot_tasks

            task_counts = [0] * self.num_cores
            # Evenly distribute hotspot tasks
            per_hot = hotspot_tasks // hotspot_count
            for h in hotspots:
                task_counts[h] = per_hot
            # Distribute any remainder among hotspots
            for _ in range(hotspot_tasks - per_hot * hotspot_count):
                task_counts[random.choice(hotspots)] += 1

            # Distribute remaining tasks among non-hotspot cores
            others = [i for i in range(self.num_cores) if i not in hotspots]
            if others:
                per_other = other_tasks // len(others)
                for o in others:
                    task_counts[o] = per_other
                for _ in range(other_tasks - per_other * len(others)):
                    task_counts[random.choice(others)] += 1

            self.cores = [core.Core(count, time) for count in task_counts]
        else:
            self.cores = [core.Core(self.task_per_core, time) for _ in range(self.num_cores)]

        for i in range(3):
            self.run(i)


    def run(self, mode):
        current_time = 0
        cores = copy.deepcopy(self.cores)

        delayed_tasks = 0
        migrations = 0
        averages = []

        while 1:
            # Check if all cores are empty
            if all(len(core.queue) == 0 for core in cores) and all(len(core.processing_tasks) == 0 for core in cores):
                break

            # Go forward in time and update processing tasks
            for core in cores:
                for task in core.processing_tasks:
                    task.processing_time -= 1
                    if task.processing_time <= 0:
                        core.processing_tasks.remove(task)

            for core in cores:
                if (mode == 0) or (mode == 1 and core.usage() > self.threshold):
                    # Migrate tasks between cores
                    counter = self.max_probes
                    while counter and core.processing_tasks:
                        receiver = random.choice(cores)
                        if receiver == core: 
                            counter -= 1
                            continue
                        donation = core.processing_tasks.pop(0)
                        if receiver.usage() < self.threshold and receiver.usage() + donation.processing_power <= 100:
                            receiver.processing_tasks.append(donation)
                            migrations += 1
                            break
                        counter -= 1
                if (mode == 2 and core.usage() < self.threshold):
                    # Redistribute tasks to balance load
                    counter = self.max_probes
                    while counter and core.processing_tasks:
                        receiver = random.choice(cores)
                        if receiver.usage() <= self.p: 
                            counter -= 1
                            continue
                        donation = receiver.processing_tasks.pop(0)
                        core.processing_tasks.append(donation)
                        migrations += 1
                        break

            average = 0
            for core in cores:
                while core.queue and core.queue[0].b_time <= current_time and core.usage() < 100:
                    if core.queue[0].processing_power + core.usage() <= 100:
                        task = core.queue.pop(0)
                        core.processing_tasks.append(task)
                    else:
                        break

                # Mark delayed tasks
                for task in core.queue:
                    if task.b_time < current_time and task not in core.delayed_tasks:
                        delayed_tasks += 1
                        core.delayed_tasks.append(task)

                average += core.usage()

            averages.append(average / self.num_cores)

            current_time += 1

        # Report results
        print(f"{mode+1}. algorithm results:")
        print(f"Total migrations: {migrations}")
        print(f"Total delayed tasks: {delayed_tasks}")
        print(f"Average CPU load: {sum(averages)/current_time:.2f}%")
        print(f"Standard deviation of CPU load: {self._std_dev(averages):.2f}%\n")

    def _std_dev(self, data):
        mean = sum(data) / len(data)
        variance = sum((x - mean) ** 2 for x in data) / len(data)
        return variance ** 0.5
