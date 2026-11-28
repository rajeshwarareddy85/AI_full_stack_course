import asyncio

async def fetch(name,delay):
    print(f"{name} is started")
    await asyncio.sleep(delay)
    print(f"{name} is finished")
    return name

async def main():
    result=await asyncio.gather(
        fetch("A",3),
        fetch("B",2),
        fetch("C",1)
    )
    print(result)

asyncio.run(main())