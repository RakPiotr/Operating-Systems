import generator, algorithms

CAPACITY = 16
PAGES = 50
REQUESTS = 10000

N_RUNS = 10

fifo_pf_sum = fifo_te_sum = 0
opt_pf_sum = opt_te_sum = 0
lru_pf_sum = lru_te_sum = 0
approx_lru_pf_sum = approx_lru_te_sum = 0
random_pf_sum = random_te_sum = 0

for _ in range(N_RUNS):
    sequence = generator.generate_sequence(REQUESTS, PAGES)

    pf, te = algorithms.FIFO(sequence, CAPACITY)
    fifo_pf_sum += pf
    fifo_te_sum += te

    pf, te = algorithms.OPT(sequence, CAPACITY)
    opt_pf_sum += pf
    opt_te_sum += te

    pf, te = algorithms.LRU(sequence, CAPACITY)
    lru_pf_sum += pf
    lru_te_sum += te

    pf, te = algorithms.APPROX_LRU(sequence, CAPACITY)
    approx_lru_pf_sum += pf
    approx_lru_te_sum += te

    pf, te = algorithms.RANDOM(sequence, CAPACITY)
    random_pf_sum += pf
    random_te_sum += te

print(f"Average statistics over {N_RUNS} runs:")
print(f"FIFO:       page faults={fifo_pf_sum / N_RUNS}, trashing events={fifo_te_sum / N_RUNS}")
print(f"OPT:        page faults={opt_pf_sum / N_RUNS}, trashing events={opt_te_sum / N_RUNS}")
print(f"LRU:        page faults={lru_pf_sum / N_RUNS}, trashing events={lru_te_sum / N_RUNS}")
print(f"ApproxLRU:  page faults={approx_lru_pf_sum / N_RUNS}, trashing events={approx_lru_te_sum / N_RUNS}")
print(f"RANDOM:     page faults={random_pf_sum / N_RUNS}, trashing events={random_te_sum / N_RUNS}")
