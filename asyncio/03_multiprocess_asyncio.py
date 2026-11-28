import asyncio
from concurrent.futures import ProcessPoolExecutor

def checking(data):
    print(f"the checking is started")
    return data[::-1]

async def main():
    loop=asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result=await loop.run_in_executor(pool,checking,"Rajeshwara_4321")
        print(f"{result}")

if __name__ == "__main__":
    asyncio.run(main())