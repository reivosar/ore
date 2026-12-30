import asyncio


async def count(item):
    await asyncio.sleep(0.2)
    return 3


async def main():
    apples, pears = await asyncio.gather(count("apple"), count("pear"))
    print(apples + pears)


asyncio.run(main())
