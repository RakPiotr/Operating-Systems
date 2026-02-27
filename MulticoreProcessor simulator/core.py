import task

class Core:
    def __init__(self, total_tasks, time):
        self.total_tasks = total_tasks
        self.time = time
        self.queue = []
        self.processing_tasks = []
        self.delayed_tasks = []
        self._generate_tasks()

    def _generate_tasks(self):
        """Generate tasks with birth times and processing power equally distributed over expected horizon"""
        # First 10 tasks at b_time=0
        num_initial = min(10, self.total_tasks)
        for _ in range(num_initial):
            t = task.Task(b_time=0)
            self.queue.append(t)
        # Distribute remaining tasks evenly over the [0, self.time] horizon
        remaining = self.total_tasks - num_initial
        if self.time and remaining > 1:
            for i in range(remaining):
                # evenly spaced integer birth times
                b_time = int(i * self.time / (remaining - 1))
                t = task.Task(b_time=b_time)
                self.queue.append(t)
        else:
            # fallback to zero birth time if horizon is zero or only one task
            for _ in range(remaining):
                t = task.Task(b_time=0)
                self.queue.append(t)

    def usage(self):
        """Return used CPU capacity (percentage) on this core."""
        return sum(t.processing_power for t in self.processing_tasks)