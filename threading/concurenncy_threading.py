import threading
import time

def sleeping():
    for i in range(1,4):
        print(f"kumar is sleeping {i}")
        time.sleep(2)

def wakeup():
    for i in range(1,4):
        print(f"he will wake up at after {i} min")
        time.sleep(3)

first=threading.Thread(target=sleeping)
second=threading.Thread(target=wakeup)

#start run thread
first.start()
second.start()

#waiting threading
first.join()
second.join()

print(f"all thread are runed successfully")