import RequestGenerator
import Algorithms
import Print

SIZE = 500
NUM_REQUESTS = 20000

print("Generating requests...")

requests = RequestGenerator.ClusteredHotspot(SIZE, NUM_REQUESTS)

print("Computing algorithms...")

fcfs_requests = Algorithms.fcfs(requests)
ssft_requests = Algorithms.ssft(requests)
scan_requests = Algorithms.scan(requests)
cscan_requests = Algorithms.cscan(requests)


Print.GeneralResults(fcfs_requests)
Print.GeneralResults(ssft_requests)
Print.GeneralResults(scan_requests)
Print.GeneralResults(cscan_requests)

# Print.Graph(requests)
