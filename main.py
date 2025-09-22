from turtledemo.penrose import start


def fcfs (processes):
     processes.sort(key= lambda  x: x['at'])
     time = 0
     results = []

     for p in processes:
         if time < p['at']:
             time = p['at']
         start_time = time
         ct = time + p['bt']
         tat = ct-p['at']
         wt = tat - p['bt']
         rt = start_time -p['at']
         results.append({
             'pid': p['pid'], 'at': p['at'], 'bt': p['bt'], 'priority': p['priority'],'ct': ct,'tat': tat,'wt':wt,'rt':rt
         })
         time = ct
     return results

def sjf_non_premptive(processes):
    processes = sorted(processes,key =lambda x:(x['at'],x['bt']))
    time, completed = 0,[]
    n = len(processes)
    done = [False] *n

    while len(completed) < n:
        ready = [p for i, p in enumerate(processes) if p['at'] <= time and not done[i]]
        if not ready:
            time +=1
            continue
        p = min(ready,key=lambda x:x['bt'])
        idx = processes.index(p)
        start_time = time
        ct = time + p['bt']
        tat = ct - p['at']
        wt = tat - p['bt']
        rt = start_time - p['at']
        completed.append({
            'pid': p['pid'], 'at': p['at'], 'bt': p['bt'],'priority': p['priority'], 'ct': ct,'tat': tat, 'wt': wt, 'rt': rt
        })
        done[idx] =  True
        time = ct
    return completed

def srtf(processes):
    n = len(processes)
    processes = sorted(processes,key=lambda x:x['at'])
    remaining_bt = [p['bt'] for p in processes]
    complete,time,finished = 0,0,[]
    start_time = [-1] * n

    while complete < n:
        ready = [i for i in range(n) if processes[i]['at'] <= time and remaining_bt[i]>0]
        if not ready:
            time += 1
            continue
        idx = min(ready,key=lambda i: remaining_bt[i])

        if start_time[idx] == -1:
            start_time[idx] = time
        remaining_bt[idx] -= 1
        time += 1
        if remaining_bt[idx] == 0:
            complete += 1
            ct = time
            tat = ct - processes[idx]['at']
            wt = tat - processes[idx]['bt']
            rt = start_time[idx] - processes[idx]['at']
            finished.append({
                'pid': processes[idx]['pid'], 'at': processes[idx]['at'], 'bt': processes[idx]['bt'],'priority': processes[idx]['priority'], 'ct': ct,'tat': tat, 'wt': wt, 'rt': rt
            })
    return sorted(finished,key= lambda x: int(x['pid'][1:]))


def priority_scheduling(processes):
    processes = sorted(processes, key=lambda x: (x['at'], x['priority']))
    time, completed = 0, []
    n = len(processes)
    done = [False] * n

    while len(completed) < n:
        ready = [p for i, p in enumerate(processes) if p['at'] <= time and not done[i]]
        if not ready:
            time += 1
            continue
        p = min(ready, key=lambda x: x['priority'])  # lowest number = highest priority
        idx = processes.index(p)
        start_time = time
        ct = time + p['bt']
        tat = ct - p['at']
        wt = tat - p['bt']
        rt = start_time - p['at']
        completed.append({
            'pid': p['pid'], 'at': p['at'], 'bt': p['bt'],'priority': p['priority'], 'ct': ct,'tat': tat, 'wt': wt, 'rt': rt
            })
        done[idx] = True
        time = ct
    return completed

def calculate_and_display(results):
    total_tat = total_wt = total_rt = 0
    n = len(results)

    print("\nProcess\tAT\tBT\tPr\tCT\tTAT\tWT\tRT")
    for p in results:
        print(f"{p['pid']}\t{p['at']}\t{p['bt']}\t{p['priority']}\t{p['ct']}\t{p['tat']}\t{p['wt']}\t{p['rt']}")
        total_tat += p['tat']
        total_wt += p['wt']
        total_rt += p['rt']

    avg_tat = total_tat / n
    avg_wt = total_wt / n
    avg_rt = total_rt / n
    throughput = n / (max(p['ct'] for p in results) - min(p['at'] for p in results))

    print("\nAverage Turnaround Time:", round(avg_tat, 2))
    print("Average Waiting Time:", round(avg_wt, 2))
    print("Average Response Time:", round(avg_rt, 2))
    print("Throughput:", round(throughput, 2), "processes/unit time")

def main():
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        at = int(input(f"Enter Arrival Time of P{i+1}: "))
        bt = int(input(f"Enter Burst Time of P{i+1}: "))
        pr = int(input(f"Enter Priority of P{i+1}: "))
        processes.append({
            'pid': f'P{i+1}',
            'at': at,
            'bt': bt,
            'priority': pr
        })

    print("\nChoose Scheduling Algorithm:")
    print("1. FCFS")
    print("2. SJF (Non-Preemptive)")
    print("3. SRTF (Preemptive SJF)")
    print("4. Priority Scheduling")
    choice = int(input("Enter choice: "))

    if choice == 1:
        results = fcfs(processes)
    elif choice == 2:
        results = sjf_non_premptive(processes)
    elif choice == 3:
        results = srtf(processes)
    elif choice == 4:
        results = priority_scheduling(processes)
    else:
        print("Invalid choice!")
        return

    calculate_and_display(results)

if __name__ == "__main__":
    main()
