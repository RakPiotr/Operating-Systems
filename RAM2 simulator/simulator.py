from process import Process
import random
import math

class Simulator:
    def __init__(self, mode, num_processes, ref_length, total_frames, pff_window, pff_lower, pff_upper, wss_window, wss_interval, total_pages):
        self.mode = mode
        self.num_processes = num_processes
        self.total_frames = total_frames
        self.ref_length = ref_length
        self.pff_window = pff_window
        self.pff_lower = pff_lower
        self.pff_upper = pff_upper
        self.wss_window = wss_window
        self.wss_interval = wss_interval
        self.total_pages = total_pages

        # decide per-process page counts and reference lengths based on mode
        if self.mode == 0:
            # same pages, same refs
            base_pages = self.total_pages // self.num_processes
            num_pages_list = [base_pages] * self.num_processes
            ref_lengths = [self.ref_length // self.num_processes] * self.num_processes
        elif self.mode == 1:
            num_pages_list = []
            remaining_pages = self.total_pages
            for _ in range(self.num_processes - 1):
                val = random.randint(1, int(remaining_pages * 0.75))
                num_pages_list.append(val)
                remaining_pages -= val
            num_pages_list.append(remaining_pages)

            ref_lengths = []
            remaining_refs = self.ref_length
            for _ in range(self.num_processes - 1):
                val = random.randint(1, int(remaining_refs * 0.75))
                ref_lengths.append(val)
                remaining_refs -= val
            ref_lengths.append(remaining_refs)
        elif self.mode == 2:
            # only pages random: random page counts, equal reference lengths
            num_pages_list = []
            remaining_pages = self.total_pages
            for _ in range(self.num_processes - 1):
                val = random.randint(1, int(remaining_pages * 0.75))
                num_pages_list.append(val)
                remaining_pages -= val
            num_pages_list.append(remaining_pages)

            # equal refs across processes
            base_refs = self.ref_length // self.num_processes
            ref_lengths = [base_refs] * self.num_processes

        # create processes with per-process parameters
        self.processes = [
            Process(pid=i+1, num_pages=num_pages_list[i], ref_length=ref_lengths[i], locality=mode)
            for i in range(self.num_processes)
        ]
        # prepare interleaved references
        self.global_refs = self._interleave_round_robin()

    def _interleave_round_robin(self):
        # Weighted interleaving: choose processes in proportion to their remaining refs
        refs = []
        ptrs = {p.pid: 0 for p in self.processes}
        active = [p for p in self.processes if ptrs[p.pid] < len(p.refs)]
        while active:
            weights = [len(p.refs) - ptrs[p.pid] for p in active]
            chosen = random.choices(active, weights=weights, k=1)[0]
            pid = chosen.pid
            refs.append(chosen.refs[ptrs[pid]])
            ptrs[pid] += 1
            active = [p for p in active if ptrs[p.pid] < len(p.refs)]
        return refs

    def run(self):
        for i in self.processes:
            print(f"Process {i.pid}: {i.num_pages} pages, {i.ref_length} references")
        strategies = {0: 'equal', 1: 'proportional', 2: 'pff', 3: 'wss'} #code: name
        results = {}
        for code, name in strategies.items():
            # stats
            alloc_changes = {p.pid: 0 for p in self.processes}
            thrash_events = 0
            frames = {p.pid: [] for p in self.processes}
            stats = {p.pid: {'faults': 0} for p in self.processes}
            fault_hist = {p.pid: [] for p in self.processes}
            ref_hist = {p.pid: [] for p in self.processes}

            # initial allocations
            if code == 1:
                sizes = {p.pid: p.num_pages for p in self.processes}
                total_size = sum(sizes.values())
                quotas = {pid: (self.total_frames * size) / total_size for pid, size in sizes.items()}
                base = self.total_frames // self.num_processes
                alloc = {pid: max(base, math.floor(quota)) for pid, quota in quotas.items()}
                assigned = sum(alloc.values())
                leftover = self.total_frames - assigned
                if leftover > 0:
                    remainders = {pid: quota - alloc[pid] for pid, quota in quotas.items()}
                    for pid in sorted(remainders, key=remainders.get, reverse=True)[:leftover]:
                        alloc[pid] += 1
            else:
                alloc = {p.pid: max(1, self.total_frames // self.num_processes) for p in self.processes}

            # simulate
            for idx, (pid, page) in enumerate(self.global_refs): # ref_id, (pid, page)
                if code == 2:
                    # PFF page fault frequency
                    if page not in frames[pid]:
                        fault_hist[pid].append(idx)
                    if idx >= self.pff_window and idx % self.pff_window == 0:
                        recent = [t for t in fault_hist[pid] if idx - t <= self.pff_window]
                        rate = len(recent) / self.pff_window
                        free = self.total_frames - sum(alloc.values())
                        if rate > self.pff_upper:
                            if free > 0:
                                alloc[pid] += 1
                                alloc_changes[pid] += 1
                            else:
                                thrash_events += 1
                        elif rate < self.pff_lower and alloc[pid] > 1:
                            alloc[pid] -= 1
                            alloc_changes[pid] += 1
                elif code == 3:
                    # WSS - Working Set Size
                    ref_hist[pid].append((idx, page))
                    ref_hist[pid] = [(t, pg) for (t, pg) in ref_hist[pid]
                                     if idx - t <= self.wss_window]
                    if idx >= self.wss_window and idx % self.wss_interval == 0:
                        wss = {p: len({pg for (t, pg) in ref_hist[p]}) for p in ref_hist}
                        total_wss = sum(wss.values())
                        if total_wss <= self.total_frames:
                            for p in wss:
                                new_alloc = max(1, wss[p])
                                if alloc[p] != new_alloc:
                                    alloc_changes[p] += 1
                                    alloc[p] = new_alloc
                        else:
                            for p, size in wss.items():
                                new_alloc = max(1, math.ceil(size / total_wss * self.total_frames))
                                if alloc[p] != new_alloc:
                                    alloc_changes[p] += 1
                                    alloc[p] = new_alloc
                            thrash_events += 1

                # handle the access
                if page in frames[pid]:
                    continue
                stats[pid]['faults'] += 1
                if len(frames[pid]) < alloc[pid]:
                    frames[pid].append(page)
                else:
                    # OPT replacement
                    future = self.global_refs[idx+1:]
                    farthest = -1
                    victim = None
                    for pg in frames[pid]:
                        try:
                            d = future.index((pid, pg))
                        except ValueError:
                            victim = pg
                            break
                        if d > farthest:
                            farthest = d
                            victim = pg
                    if victim is None:
                        victim = frames[pid][0]
                    frames[pid].remove(victim)
                    frames[pid].append(page)

            # summary of this strategy
            total_f = sum(stats[pid]['faults'] for pid in stats)
            total_adj = sum(alloc_changes.values())
            print(f"=== Strategy: {name} ===")
            for i in alloc:
                print(f"Initial allocation for Process {i}: {alloc[i]} frames")
            print(f"Total faults: {total_f}")
            print(f"Total adjustments: {total_adj}")
            print(f"Thrashing events: {thrash_events}\n")
            results[name] = stats