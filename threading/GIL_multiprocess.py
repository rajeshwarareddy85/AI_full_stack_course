from multiprocessing import Process
import time

def execute():
    print("start runnning code ....")
    count=0
    for _ in range(100_000_000):
        count+=1
    print("ending the running code....")

if __name__=="__main__":
    start=time.time()
    p1=Process(target=execute)
    p2=Process(target=execute)

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    end=time.time()

    print(f"the time taken to execute code {end-start:.2f} in seconds..")    