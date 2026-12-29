import asyncio
async def load(chapter):
    await asyncio.sleep(0)
    return f"Chapter {chapter}"
async def main():
    return await asyncio.gather(load(3), load(1))
print(asyncio.run(main()))
