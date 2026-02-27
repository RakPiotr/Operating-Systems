from simulator import Simulator

Simulator(
    mode=1,  # 0: same pages, same refs; 1: random pages and refs
    num_processes=5,
    ref_length=100000,
    total_frames=30,
    pff_window=100,
    pff_lower=0.1,
    pff_upper=0.15,
    wss_window=100,
    wss_interval=50,
    total_pages=150
).run()