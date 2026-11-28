def tea_stall():
    print("welcome to teqa stall order please:")
    take=yield
    while True:
        print(f"preparing #{take}")
        take=yield

stall=tea_stall()
next(stall)

stall.send("one ginger tea")
stall.send("one black coffee")
