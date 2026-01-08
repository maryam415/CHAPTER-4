try:
    from do_something import do_something
except Exception:
    # Fallback implementation if do_something.py cannot be resolved.
    # This simple function simulates some work and appends a result to out_list.
    def do_something(size, out_list):
        total = 0
        for i in range(size):
            total += i
        out_list.append(total)

import time
import multiprocessing


if __name__ == "__main__":
    start_time = time.time()
    size = 10000000   
    procs = 10   
    jobs = []
    for i in range(0, procs):
        out_list = list()
        process = multiprocessing.Process\
                  (target=do_something,args=(size,out_list))
        jobs.append(process)

    for j in jobs:
        j.start()

    for j in jobs:
        j.join()

    print ("List processing complete.")
    end_time = time.time()
    print("multiprocesses time=", end_time - start_time)
