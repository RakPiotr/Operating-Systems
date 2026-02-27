import matplotlib.pyplot as plt

def AllResults(results):
    print("-" * 50)
    print(f"Average distance: {results[0]}")
    print(f"Completed tasks: {results[1]}")
    print(f"Average response time: {results[2]}")
    print(f"95thpercentile: {results[3]}")
    print("Unfinished requests:")
    counter = 0
    for req in results[4:]:
        counter += 1
        print(f"ID: {req.id}, waiting_time: {req.deadline-req.btime} birth_time: {req.btime}, deadline: {req.deadline}, position: {req.position} completion_time: {req.completion_time}")

def GeneralResults(results):
    print("-" * 50)
    print(f"Average distance: {results[0]}")
    print(f"Completed tasks: {results[1]}")
    print(f"Average response time: {results[2]}")
    print(f"95thpercentile: {results[3]}")

  
def Graph(results):
    values = [req.position for req in results[2:]]
    plt.figure()
    plt.hist(values, bins=500)
    plt.title("Positions of Requests distribution")
    plt.xlabel("Position")
    plt.ylabel("Frequency")
    plt.show()