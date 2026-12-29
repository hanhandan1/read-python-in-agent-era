import asyncio
async def load(chapter):
    await asyncio.sleep(0)
    return f"Chapter {chapter}"
async def main():
    return await asyncio.gather(load(1), load(3))
print(asyncio.run(main()))
