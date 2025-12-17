# Multiprocessing = Running tasks in parallel CPU cores, bypasses GIL used for threading
#                 multiprocessing  - it is better for cpu bound tasks (heavy cpu usage)
#                 multithreading  - it is better for io bound tasks (waiting around)

from multiprocessing import Process, cpu_count
import time

start_time = time.perf_counter()
def counter(num):
    count = 0
    while count < num:
        count += 1

def main():

    print(cpu_count())

    a = Process(target=counter, args=(125000000/2,))
    b = Process(target=counter, args=(125000000/2,))
    c = Process(target=counter, args=(125000000/2,))
    d = Process(target=counter, args=(125000000/2,))
    e = Process(target=counter, args=(125000000/2,))
    f = Process(target=counter, args=(125000000/2,))
    g = Process(target=counter, args=(125000000/2,))
    h = Process(target=counter, args=(125000000/2,))
    i = Process(target=counter, args=(125000000/2,))
    j = Process(target=counter, args=(125000000/2,))
    k = Process(target=counter, args=(125000000/2,))
    l = Process(target=counter, args=(125000000/2,))
    m = Process(target=counter, args=(125000000/2,))
    n = Process(target=counter, args=(125000000/2,))
    o = Process(target=counter, args=(125000000/2,))
    p = Process(target=counter, args=(125000000/2,))

    a.start()
    b.start()
    c.start()
    d.start()
    e.start()
    f.start()
    g.start()
    h.start()
    i.start()
    j.start()
    k.start()
    l.start()
    m.start()
    n.start()
    o.start()
    p.start()

    a.join()
    b.join()
    c.join()
    d.join()
    e.join()
    f.join()
    g.join()
    h.join()
    i.join()
    j.join()
    k.join()
    l.join()
    m.join()
    n.join()
    o.join()
    p.join()


    end_time = time.perf_counter()
    print("Finished in:", end_time-start_time, "seconds")

    # this computer has 8 max cpu processors (so every function after that hits the overhead)
    # I am not sure why there is such a big change in time every time I run the function
    #       It seems to be somewhere around 4.00 - 4.22 seconds to run this (a-p)
    # seems to also be random every time on how long it will take

if __name__ == '__main__':
    main()