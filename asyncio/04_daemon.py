import threading
import time

def checking():
    while True:
        print(f"the cheking whether the thread is running or not")
        time.sleep(3)


t=threading.Thread(target=checking, daemon=True)
t.start()
print("checking is done")