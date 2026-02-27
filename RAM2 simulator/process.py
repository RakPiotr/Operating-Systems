import random

class Process:
    def __init__(self, pid, num_pages, ref_length, locality):
        self.pid = pid
        self.num_pages = num_pages
        self.ref_length = ref_length
        self.locality = locality
        self.refs = self._generate_refs()
        self.index = 0

    def _generate_refs(self):
        if not self.locality:
            return [(self.pid, random.randint(1, self.num_pages)) for _ in range(self.ref_length)]
        weights = [random.randint(1, 10) for _ in range(self.num_pages)]
        pages = list(range(1, self.num_pages + 1))
        chosen_pages = random.choices(pages, weights=weights, k=self.ref_length)
        return [(self.pid, page) for page in chosen_pages]
    
    def next_ref(self):
        if self.index < len(self.refs):
            page = self.refs[self.index]
            self.index += 1
            return page
        return None