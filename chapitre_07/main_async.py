import asyncio
import time


async def add(a,b):
    await asyncio.sleep(1)
    return a+b

async def main():
    # print('Hello ...')
    # await asyncio.sleep(1)
    # print('... World!')
    # r = await add(2,3)
    # print(r)
    # r = await add(2,3)
    # print(r)
    start = time.perf_counter()
    r = await asyncio.gather(add(2,3),add(5,6),add(8,16))
    print(r)
    end = time.perf_counter()
    print(f"{end-start:.3}s")
    
    
if __name__=='__main__':
    asyncio.run(main())

