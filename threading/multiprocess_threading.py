from multiprocessing import Process
import time

def sleeping(name):
    print(f"it time to sleep {name}")
    time.sleep(3)
    print(f"it time to wake up {name}")

if __name__== "__main__":
    sleep=[
       Process(target=sleeping, args=(f"rajesh it's already {i+1} am",))
       for i in range(3)
   ]

#starting threading

    for p in sleep:
        p.start()

#waiting threading to create
    for p in sleep:
        p.join()

    print("all done")
