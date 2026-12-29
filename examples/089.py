import asyncio
async def load(chapter):
    await asyncio.sleep(0)
    return f"第{chapter}章"
async def main():
    return await asyncio.gather(load(3), load(1))
print(asyncio.run(main()))
