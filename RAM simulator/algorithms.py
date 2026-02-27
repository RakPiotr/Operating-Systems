import random

def FIFO(sequence, capacity):
    page_faults = 0
    trashing_events = 0
    consecutive_faults = 0
    pages_in_ram = []
    for page in sequence:
        if page not in pages_in_ram:
            page_faults += 1
            consecutive_faults += 1
            if consecutive_faults >= capacity:
                trashing_events += 1
                consecutive_faults = 0
            if len(pages_in_ram) < capacity:
                pages_in_ram.append(page)
            else:
                pages_in_ram.pop(0)
                pages_in_ram.append(page)
        else:
            consecutive_faults = 0
    return page_faults, trashing_events

def LRU(sequence, capacity):
    page_faults = 0
    trashing_events = 0
    consecutive_faults = 0
    pages_in_ram = []
    for page in sequence:
        if page in pages_in_ram:
            consecutive_faults = 0
            pages_in_ram.remove(page)
            pages_in_ram.append(page)
        else:
            page_faults += 1
            consecutive_faults += 1
            if consecutive_faults >= capacity:
                trashing_events += 1
                consecutive_faults = 0
            if len(pages_in_ram) < capacity:
                pages_in_ram.append(page)
            else:
                pages_in_ram.pop(0)
                pages_in_ram.append(page)
    return page_faults, trashing_events

def APPROX_LRU(sequence, capacity):
    page_faults = 0
    trashing_events = 0
    consecutive_faults = 0
    pages_in_ram = []
    ref_bits = {}
    pointer = 0
    for page in sequence:
        if page in pages_in_ram:
            consecutive_faults = 0
            ref_bits[page] = 1
        else:
            page_faults += 1
            consecutive_faults += 1
            if consecutive_faults >= capacity:
                trashing_events += 1
                consecutive_faults = 0
            if len(pages_in_ram) < capacity:
                pages_in_ram.append(page)
                ref_bits[page] = 0
            else:
                while True:
                    current = pages_in_ram[pointer]
                    if ref_bits[current] == 0:
                        del ref_bits[current]
                        pages_in_ram[pointer] = page
                        ref_bits[page] = 0
                        pointer = (pointer + 1) % capacity
                        break
                    else:
                        ref_bits[current] = 0
                        pointer = (pointer + 1) % capacity
    return page_faults, trashing_events

def RANDOM(sequence, capacity):
    page_faults = 0
    trashing_events = 0
    consecutive_faults = 0
    pages_in_ram = []
    for page in sequence:
        if page not in pages_in_ram:
            page_faults += 1
            consecutive_faults += 1
            if consecutive_faults >= capacity:
                trashing_events += 1
                consecutive_faults = 0
            if len(pages_in_ram) < capacity:
                pages_in_ram.append(page)
            else:
                choice = random.choice(pages_in_ram)
                pages_in_ram.remove(choice)
                pages_in_ram.append(page)
        else:
            consecutive_faults = 0
    return page_faults, trashing_events


def OPT(sequence, capacity):
    positions = {}
    for idx, page in enumerate(sequence):
        positions.setdefault(page, []).append(idx)
    next_index = {page: 0 for page in positions}

    page_faults = 0
    trashing_events = 0
    consecutive_faults = 0
    pages_in_ram = []

    for current_idx, page in enumerate(sequence):
        next_index[page] += 1

        if page not in pages_in_ram:
            page_faults += 1
            consecutive_faults += 1
            if consecutive_faults >= capacity:
                trashing_events += 1
                consecutive_faults = 0

            if len(pages_in_ram) < capacity:
                pages_in_ram.append(page)
                
            else:
                farthest_next = -1
                victim = None
                for resident in pages_in_ram:
                    idx_list = positions[resident]
                    pointer = next_index[resident]
                    next_use = idx_list[pointer] if pointer < len(idx_list) else float('inf')
                    if next_use > farthest_next:
                        farthest_next = next_use
                        victim = resident

                pages_in_ram.remove(victim)
                pages_in_ram.append(page)
        else:
            consecutive_faults = 0

    return page_faults, trashing_events
