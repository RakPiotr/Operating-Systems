class Request:
    _counter = 0

    def __init__(self, btime, deadline, position):
        self.id = Request._counter
        Request._counter += 1

        self.btime = btime
        self.position = position
        self.deadline = deadline
        self.completion_time = None