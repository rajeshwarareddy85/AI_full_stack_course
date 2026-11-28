def local_chai():
    yield "masala chai"
    yield "ginger chai"

def imported_chai():
    yield "mathoo"
    yield "Oolan"

def chai_stall():
    yield from local_chai()
    yield from imported_chai()

for chai in chai_stall():
    print(chai)

def stall_close():
    try:
        while True:
            order=yield "your order is preparing"
    except:
        print("stall is currently closed")
stall=stall_close()
print(next(stall))