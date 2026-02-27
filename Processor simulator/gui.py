import tkinter as tk
import random
from process import Process

# ---------------------
# Global Variables
# ---------------------
mode = 2  # 0 = FCFS, 1 = SJF, 2 = RR
overload = 0.4  # chance to add a new process each tick
tick = 100  # time between each tick in ms

calculated_process = 0   # Index of the currently running process
time_elapsed = 1
time_running = False
process_list = []
total_waiting_time = 0
number_of_switches = 0

# Round Robin Quantum
RR_QUANTUM = 3
rr_time_slice = RR_QUANTUM  # how many time units left before switching in RR mode

root = None
time_label = None
process_display = None
start_stop_button = None

def update_time():
    global time_elapsed, time_running
    global process_list, calculated_process, mode
    global rr_time_slice, RR_QUANTUM
    global root, time_label
    global total_waiting_time, number_of_switches

    if time_running:
        if random.random() < overload:  # probability of generating new process
            new_process = Process(time_elapsed)
            process_list.append(new_process)
            update_process_display()

        if process_list:  # if list is not empty
            current_proc = process_list[calculated_process]
            if current_proc.time_left == 0:  # deleting process if it is finished
                last_process = process_list.pop(calculated_process)
                number_of_switches += 1
                if not process_list:  # if list is empty
                    time_elapsed += 1
                    time_label.config(text=f"Time: {time_elapsed}")
                    update_process_display()
                    root.after(tick, update_time)
                    return

                if mode == 1:  # SJF
                    calculated_process = find_shortest_job_index()
                    if len(process_list) != 1:
                        last_process = time_elapsed - last_process.arrival_time
                        total_waiting_time += process_list[calculated_process].last_calculated
                elif mode == 2:  # RR
                    rr_time_slice = RR_QUANTUM
                    if calculated_process >= len(process_list):
                        calculated_process = 0
                elif mode == 0:  # FCFS
                        last_process.last_calculated = time_elapsed - last_process.arrival_time
                        total_waiting_time += process_list[calculated_process].last_calculated

            else:
                if mode == 1:  # SJF
                    if not process_list_is_valid_index(calculated_process):
                        calculated_process = find_shortest_job_index()
                        number_of_switches += 1

                elif mode == 2:  # RR
                    rr_time_slice -= 1
                    if rr_time_slice <= 0:
                        calculated_process = (calculated_process + 1) % len(process_list)
                        rr_time_slice = RR_QUANTUM
                        if len(process_list) != 1:
                            number_of_switches += 1
                            process_list[calculated_process].last_calculated = time_elapsed - process_list[calculated_process].arrival_time
                            total_waiting_time += process_list[calculated_process].last_calculated

            if 0 <= calculated_process < len(process_list):
                process_list[calculated_process].run()

        time_elapsed += 1
        time_label.config(text=f"Time: {time_elapsed}")
        update_process_display()
    root.after(tick, update_time)

def find_shortest_job_index():
    global process_list
    return min(range(len(process_list)), key=lambda i: process_list[i].time_left)

def process_list_is_valid_index(i):
    return 0 <= i < len(process_list)

def toggle_time():
    global time_running, start_stop_button
    time_running = not time_running
    start_stop_button.config(text="Stop" if time_running else "Start")

def update_process_display():
    global process_display, process_list, time_elapsed, calculated_process
    process_display.delete(0, tk.END)

    for i, p in enumerate(process_list):
        text = f"Process {p.id}: Time Left={p.time_left}"
        process_display.insert(tk.END, text)
        idx = process_display.size() - 1
        if i == calculated_process:
            process_display.itemconfig(idx, bg="red")
        else:
            process_display.itemconfig(idx, bg="white")

    if number_of_switches > 0:
        avg_time_label.config(text=f"Total waiting time: {(total_waiting_time/number_of_switches):.2f}")

def create_gui():
    global root, time_label, process_display, start_stop_button, avg_time_label

    root = tk.Tk()
    root.title("Processor Scheduler")

    # Time + Start/Stop Button
    time_frame = tk.Frame(root)
    time_frame.grid(row=0, column=0, padx=10, pady=10)

    time_label = tk.Label(time_frame, text=f"Time: {time_elapsed}", font=("Helvetica", 14))
    time_label.grid(row=0, column=0, padx=10, pady=10)
    
    start_stop_button = tk.Button(time_frame, text="Start", command=toggle_time)
    start_stop_button.grid(row=0, column=1, padx=10, pady=10)

    # Average CPU Access Time
    avg_time_label = tk.Label(root, text="Avg CPU Access Time: 0.00", font=("Helvetica", 14))
    avg_time_label.grid(row=0, column=2, padx=10, pady=10)

    # Process List + Scrollbar
    process_frame = tk.Frame(root)
    process_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

    scrollbar = tk.Scrollbar(process_frame, orient=tk.VERTICAL)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    process_display = tk.Listbox(process_frame, width=50, height=15, yscrollcommand=scrollbar.set)
    process_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=process_display.yview)

    update_time()

    return root