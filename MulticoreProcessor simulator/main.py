# We have a tasks, wich have its duration (time needed to calculate) and required computing power in percentage
# and now, we have 3 diffrent strategies to distribute this tasks between N cores
# first strategy is with only treshold
# second stategy have certain treshold Z, wich is the maximum random jumps between cores
# Third strategy has both above, but it also has lower treshold and redistribution of tasks
# computing power between 3-15%
# average load
# standart diviation
# number of migration
# delayed tasks
# suggested not one big queue, but queue for each core seperately

import processor

# Simulation parameters: adjust as needed
NUM_CORES = 75
TOTAL_TASKS = 500
MODE = 0
TIME = 900
# strategy parameters
THRESHOLD = 70        # percent usage threshold p
MAX_PROBES = 5         # max number of probes z
P = 85

sim = processor.Processor(NUM_CORES, TOTAL_TASKS, THRESHOLD, MAX_PROBES, P, MODE, TIME)
