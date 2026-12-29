import asyncio
async def read():
    print("enter function")
    await asyncio.sleep(0)
    return "contents"
job = read()
print("object created")
print(asyncio.run(job))
